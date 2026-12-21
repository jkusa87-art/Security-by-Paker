"""Portable, bounded machine learning inference for AI Security by Paker.
The bundled model classifies synthetic byte profiles, NOT malware.
AI research evidence is deliberately kept separate from antivirus verdicts.
GPL-3.0-only.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
import hashlib
import json
import math
from pathlib import Path
import re
from typing import Sequence

AI_LIMIT = 8 * 1024 * 1024
MIN_BYTES = 64
FEATURE_SCHEMA = "paker-byte-histogram-v1"
FEATURES = tuple(f"band_{i:02}" for i in range(16)) + (
    "entropy", "printable_ascii", "zero_fraction", "dominant_fraction")
MODEL_LIMIT = 64 * 1024
MODEL_ID = "paker-profile-demo-v1"
MODEL_SHA256 = "f2e5bbaf2719d80402c0c01c28a7dc46b6df6759bfbbb9f4813960ecb01f0647"
DEMO_PATH = Path(__file__).parent / "models" / "profile-demo-v1.json"


@dataclass(frozen=True)
class Analysis:
    model_id: str
    status: str
    task: str
    score: float | None = None
    entropy_bits: float | None = None
    bytes_analyzed: int = 0
    code: str = ""
    # No field called "verdict" or "risk": the experimental score is not a
    # probability of malware and cannot participate in scanner aggregation.
    validated_for_malware: bool = False


def features_from_counts(counts: Sequence[int]) -> tuple[float, ...]:
    """Complete-file byte histogram, not a sampled prefix.

    This independent feature schema can also be fed by curated EMBER2024
    raw histogram counts, after verifying the file type, label and provenance.
    """
    if len(counts) != 256 or any(type(c) is not int or c < 0 for c in counts):
        raise ValueError("invalid histogram")
    n = sum(counts)
    if n < MIN_BYTES or n > AI_LIMIT:
        raise ValueError("unsupported file size")
    p = tuple(c / n for c in counts)
    entropy = -sum(v * math.log2(v) for v in p if v)
    return tuple(sum(p[i:i+16]) for i in range(0,256,16)) + (
        entropy / 8, sum(p[32:127]), p[0], max(p))


def count_bytes(data: bytes) -> list[int]:
    c = Counter(data)
    return [c[i] for i in range(256)]


def _number(value):
    if type(value) not in (int,float) or abs(value) > 10_000 or not math.isfinite(value):
        raise ValueError("invalid model coefficient")
    return float(value)


def _reject_duplicate_keys(pairs):
    result = {}
    for key,value in pairs:
        if key in result:
            raise ValueError("duplicate model key")
        result[key] = value
    return result


@dataclass(frozen=True)
class ProfileModel:
    model_id: str
    task: str
    weights: tuple[float,...]
    bias: float

    @classmethod
    def from_bytes(cls, data: bytes, expected_sha256: str):
        if len(data) > MODEL_LIMIT:
            raise ValueError("model too large")
        if not re.fullmatch(r"[a-f0-9]{64}", expected_sha256 or ""):
            raise ValueError("expected SHA-256 required")
        if hashlib.sha256(data).hexdigest() != expected_sha256:
            raise ValueError("model integrity mismatch")
        try:
            doc = json.loads(data.decode("utf-8"), object_pairs_hook=_reject_duplicate_keys)
        except (UnicodeError, RecursionError, ValueError) as exc:
            raise ValueError("invalid model JSON") from exc
        expected_keys = {"format","feature_schema","features","model_id","task","weights","bias","validated_for_malware"}
        if (not isinstance(doc,dict) or set(doc)!=expected_keys or doc.get("format") != "paker-logistic-v1"
                or doc.get("feature_schema") != FEATURE_SCHEMA or doc.get("features") != list(FEATURES)
                or doc.get("validated_for_malware") is not False):
            raise ValueError("unsupported or unvalidated model format")
        task = doc["task"]
        model_id = doc["model_id"]
        if (task not in ("synthetic-profile","malware-research") or not isinstance(model_id,str)
                or not re.fullmatch(r"[a-z0-9-]{1,80}",model_id)):
            raise ValueError("invalid model identity")
        if not isinstance(doc["weights"],list) or len(doc["weights"]) != len(FEATURES):
            raise ValueError("wrong feature dimension")
        return cls(model_id, task, tuple(_number(x) for x in doc["weights"]),_number(doc["bias"]))

    def predict(self, features):
        if len(features)!=len(self.weights) or any(not math.isfinite(x) or not 0 <= x <= 1.000000000001 for x in features):
            raise ValueError("invalid features")
        # Numerically stable logistic inference, no external code loading.
        z = self.bias + math.fsum(w*x for w,x in zip(self.weights,features))
        e = math.exp(-abs(z))
        return 1/(1+e) if z >= 0 else e/(1+e)

    def evaluate(self, counts, size):
        if counts is None or size > AI_LIMIT:
            return Analysis(self.model_id,"skipped",self.task,code="size_limit")
        if size < MIN_BYTES:
            return Analysis(self.model_id,"skipped",self.task,code="too_small")
        if sum(counts)!=size:
            return Analysis(self.model_id,"incomplete",self.task,code="histogram_mismatch")
        try:
            features = features_from_counts(counts)
            return Analysis(self.model_id,"experimental",self.task,round(self.predict(features),6),
                            round(features[16]*8,6),size,"not_a_verdict")
        except (ValueError,ArithmeticError):
            return Analysis(self.model_id,"incomplete",self.task,code="invalid_features")


def demo_model() -> ProfileModel:
    # Pinned digest detects accidental corruption. It is not a replacement for
    # a signed installer or a signed model update mechanism.
    with DEMO_PATH.open("rb") as f:
        model = ProfileModel.from_bytes(f.read(MODEL_LIMIT+1),MODEL_SHA256)
    if model.model_id!=MODEL_ID or model.task!="synthetic-profile":
        raise ValueError("unexpected bundled model")
    return model
