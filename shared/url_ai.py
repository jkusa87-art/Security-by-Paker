"""Offline lexical phishing analysis; never performs DNS, HTTP or other I/O.
GPL-3.0-only. Scores are not proof of safety or of phishing.
"""
from __future__ import annotations
from dataclasses import dataclass
import hashlib
import ipaddress
import json
import math
from pathlib import Path
import re
from urllib.parse import urlsplit
from .ai import _reject_duplicate_keys

MAX_URL = 4096
MODEL_PATH = Path(__file__).parent / "models" / "url-phishing-v1.json"
MODEL_SHA256 = "121c7b35c84133cb4a7515180a1f9c9c0f131520b5dac7c68f901ca75aac28e4"
SCHEMA = "paker-url-host-v1"
FEATURES = (
    "len_url", "len_host", "len_path", "len_query", "len_fragment",
    "host_labels", "host_digits", "host_hyphens", "host_max_label",
    "url_digits", "url_percent", "url_at", "url_equals", "url_ampersand",
    "path_depth", "url_hyphens", "url_underscores", "https",
    "ip_literal", "host_punycode", "credentials", "explicit_port",
    "has_query", "has_fragment", "path_nonempty", "host_www",
    "url_letters", "url_special", "host_entropy",
)
# These are local structural observations, not signatures or verdicts.
RULES = ("credentials", "ip_literal", "host_punycode", "explicit_port")

@dataclass(frozen=True)
class Parsed:
    canonical: str
    domain: str
    features: tuple[float, ...]
    observations: tuple[str, ...]

def parse_url(raw: str) -> Parsed:
    if (not isinstance(raw, str) or not 1 <= len(raw) <= MAX_URL
            or any(c.isspace() or not c.isprintable() or c == "\\" for c in raw)):
        raise ValueError("invalid URL characters or length")
    try:
        p = urlsplit(raw)
        if p.scheme not in ("http", "https") or not p.netloc or not p.hostname:
            raise ValueError("HTTP(S) URL with hostname required")
        # Percent-encoded hostname or ambiguous numeric IPv4 forms are not
        # interpreted as browser destinations. Decline unsupported syntax.
        hostname = p.hostname.rstrip(".").lower()
        if not hostname or "%" in hostname:
            raise ValueError("unsupported hostname")
        port = p.port
        try:
            ip = ipaddress.ip_address(hostname)
        except ValueError:
            ip = None
        if ip is not None:
            host = ip.compressed
        else:
            if ":" in hostname or re.fullmatch(r"[0-9.]+", hostname):
                raise ValueError("ambiguous numeric hostname")
            host = hostname.encode("idna").decode("ascii").lower()
            labels = host.split(".")
            if len(host) > 253 or not all(re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", l) for l in labels):
                raise ValueError("invalid hostname")
            if re.fullmatch(r"(?:[0-9]+|0x[0-9a-f]+)", labels[-1]):
                raise ValueError("ambiguous numeric hostname")
        if p.netloc.count("@") > 1:
            raise ValueError("ambiguous credentials")
        credentials = p.username is not None
        net_host = "["+host+"]" if ":" in host else host
        userinfo = p.netloc.rsplit("@", 1)[0]+"@" if credentials else ""
        canonical = p.scheme+"://"+userinfo+net_host+(":"+str(port) if port is not None else "")+p.path
        # Preserve empty query/fragment delimiters, they are lexical signals.
        if "?" in raw.split("#",1)[0]: canonical += "?"+p.query
        if "#" in raw: canonical += "#"+p.fragment
        if len(canonical)>MAX_URL:
            raise ValueError("canonical URL too long")
    except (UnicodeError, ValueError) as e:
        raise ValueError("invalid or unsupported HTTP(S) URL") from e
    labels=host.split(".")
    # Domain grouping is intentionally conservative: common multi-level
    # suffixes are grouped by three labels, others by two. Not a full PSL.
    suffix=".".join(labels[-2:])
    multi = {"co.uk","org.uk","ac.uk","com.au","net.au","org.au","co.nz","co.jp","co.in",
             "com.br","com.mx","com.cn","com.tw","co.za","com.pl","net.pl","org.pl"}
    domain=host if ip is not None else ".".join(labels[-(3 if suffix in multi else 2):])
    flags={"credentials":credentials,"ip_literal":ip is not None,
           "host_punycode":any(l.startswith("xn--") for l in labels),
           "explicit_port":port is not None}
    def loglen(s): return math.log1p(len(s))
    def nchar(s,c): return math.log1p(s.count(c))
    def ratio(s, f): return sum(f(c) for c in s)/max(1,len(s))
    def digit(c): return "0" <= c <= "9"
    def letter(c): return "a" <= c.lower() <= "z" and c.isascii()
    # Removing a leading www is important: source datasets encode this differently.
    host = host[4:] if host.startswith("www.") and len(labels)>2 else host
    labels = host.split(".")
    counts={c:host.count(c) for c in sorted(set(host))}
    entropy=-sum((v/len(host))*math.log2(v/len(host)) for v in counts.values())
    x=(loglen(canonical),loglen(host),loglen(p.path),loglen(p.query),loglen(p.fragment),
       math.log1p(len(labels)),ratio(host,digit),nchar(host,"-"),math.log1p(max(map(len,labels))),
       ratio(canonical,digit),nchar(canonical,"%"),nchar(canonical,"@"),nchar(canonical,"="),
       nchar(canonical,"&"),math.log1p(sum(bool(s) for s in p.path.split("/"))),
       nchar(canonical,"-"),nchar(canonical,"_"),float(p.scheme=="https"),
       float(flags["ip_literal"]),float(flags["host_punycode"]),float(credentials),float(port is not None),
       float("?" in raw.split("#",1)[0]),float("#" in raw),float(p.path not in ("","/")),
       float(host.startswith("www.")),ratio(canonical,letter),
       ratio(canonical,lambda c: not letter(c) and not digit(c)),entropy)
    return Parsed(canonical,domain,x,tuple(k for k in RULES if flags[k]))

@dataclass(frozen=True)
class UrlModel:
    weights: tuple[float,...]
    bias: float
    review_threshold: float
    high_threshold: float

    @classmethod
    def from_bytes(cls,data: bytes, expected_sha: str):
        if len(data)>65536 or not re.fullmatch(r"[0-9a-f]{64}",expected_sha):
            raise ValueError("invalid model size or digest")
        if hashlib.sha256(data).hexdigest()!=expected_sha:
            raise ValueError("phishing model integrity mismatch")
        try:
            m=json.loads(data.decode("utf-8"), object_pairs_hook=_reject_duplicate_keys)
            if set(m)!={"format","schema","features","weights","bias","review_threshold","high_threshold"} or m["format"]!="paker-url-logistic-v1" or m["schema"]!=SCHEMA or m["features"]!=list(FEATURES):
                raise ValueError("unsupported model")
            def n(x):
                if type(x) not in (int,float) or not math.isfinite(x) or abs(x)>10000: raise ValueError("invalid coefficient")
                return float(x)
            w=tuple(n(v) for v in m["weights"])
            r,h=n(m["review_threshold"]),n(m["high_threshold"])
            if len(w)!=len(FEATURES) or not 0<r<h<1: raise ValueError("invalid model dimensions or thresholds")
            return cls(w,n(m["bias"]),r,h)
        except (TypeError,KeyError,UnicodeError,RecursionError,ValueError) as e:
            raise ValueError("invalid phishing model") from e

    def predict(self,x):
        if len(x)!=len(FEATURES) or any(not math.isfinite(v) for v in x): raise ValueError("invalid features")
        z=self.bias+math.fsum(w*v for w,v in zip(self.weights,x))
        e=math.exp(-abs(z))
        return 1/(1+e) if z>=0 else e/(1+e)

def load_model():
    with MODEL_PATH.open("rb") as f:
        return UrlModel.from_bytes(f.read(65537),MODEL_SHA256)

def inspect_url(raw: str, model: UrlModel | None = None):
    p=parse_url(raw)
    model=model or load_model()
    score=model.predict(p.features)
    status="high_signal" if score>=model.high_threshold else "review" if score>=model.review_threshold or p.observations else "low_signal"
    # Never include the raw URL, domain, credentials, query or fragment.
    return {"model":"paker-url-phishing-v1","task":"lexical-phishing",
            "status":status,"score":round(score,6),"observations":list(p.observations),
            "verdict":"not_a_safety_verdict","network_used":False}
