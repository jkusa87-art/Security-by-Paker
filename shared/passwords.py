"""Local password generation only; no storage or collection. GPL-3.0-only."""
import secrets
UPPER="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
LOWER="abcdefghijklmnopqrstuvwxyz"
DIGITS="0123456789"
SYMBOLS="!@#$%^&*_-+=?"
GROUPS=(UPPER,LOWER,DIGITS,SYMBOLS)
ALPHABET="".join(GROUPS)
MIN_LENGTH=16
MAX_LENGTH=128
DEFAULT_LENGTH=24

def generate_password(length=DEFAULT_LENGTH):
    if type(length) is not int or not MIN_LENGTH<=length<=MAX_LENGTH:
        raise ValueError("unsupported password length")
    # Rejection sampling retains uniformity over strings satisfying the
    # composition condition rather than adding fixed-position characters.
    while True:
        password="".join(secrets.choice(ALPHABET) for _ in range(length))
        if all(any(c in group for c in password) for group in GROUPS):
            return password
