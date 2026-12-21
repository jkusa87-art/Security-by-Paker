"""Plain display of untrusted paths and labels."""

def safe_text(value):
    # Prevent control characters and bidi overrides from disguising paths.
    return "".join(c if c.isprintable() and c not in "\u202a\u202b\u202d\u202e\u202c\u2066\u2067\u2068\u2069" else "\ufffd"
                   for c in str(value))
