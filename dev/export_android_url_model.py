"""Generate numeric-only Java source for the pinned bundled model."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from shared.url_ai import load_model, MODEL_SHA256, FEATURES
root=Path(__file__).resolve().parents[1]
m=load_model()
out=root/"android/app/src/main/java/io/github/jkusa87art/security/GeneratedUrl.java"
out.write_text("// Generated from pinned URL model; GPL-3.0-only.\n"
    "package io.github.jkusa87art.security;\n"
    "final class GeneratedUrl {\n"
    f'    static final String SHA256 = "{MODEL_SHA256}";\n'
    f"    static final double BIAS = {m.bias!r};\n"
    f"    static final double REVIEW = {m.review_threshold!r};\n"
    f"    static final double HIGH = {m.high_threshold!r};\n"
    "    static final double[] W = {"+", ".join(repr(x) for x in m.weights)+"};\n"
    "}\n",encoding="utf-8")
