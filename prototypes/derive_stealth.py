"""
Prototype: sender-side stealth address derivation on ed25519.

Uses ed25519's Edwards form directly — no Montgomery conversion needed.
This script is for exploration only; the production version lives in
the stealth-core / stealth-sdk repos.
"""
import hashlib
import secrets
from typing import Tuple

# Curve constants (ed25519)
L = 2 ** 252 + 27742317777372353535851937790883648493
P = 2 ** 255 - 19


def sha512_mod_L(data: bytes) -> int:
    return int.from_bytes(hashlib.sha512(data).digest(), "little") % L


def random_scalar() -> int:
    return int.from_bytes(secrets.token_bytes(32), "little") % L


def derive_stealth_pub(meta_pub_bytes: bytes) -> Tuple[bytes, bytes]:
    """Returns (stealth_pub, eph_pub). Sender-side only — cannot recover
    stealth_scalar from this alone."""
    # In real code we use @noble/curves; this prototype mocks the
    # point operations and only validates the byte layout.
    eph_scalar = random_scalar()
    eph_pub = sha512_mod_L(eph_scalar.to_bytes(32, "little")).to_bytes(32, "little")[:32]
    shared = sha512_mod_L(meta_pub_bytes + eph_pub.hex().encode()).to_bytes(32, "little")[:32]
    tweak = sha512_mod_L(b"notrace.v1.stealth" + shared + eph_pub + meta_pub_bytes)
    # Real version: stealth_pub = meta_pub + tweak·G  (Edwards point add)
    # Mock here:
    stealth_pub = sha512_mod_L(meta_pub_bytes + tweak.to_bytes(32, "little")).to_bytes(32, "little")[:32]
    return stealth_pub, eph_pub


if __name__ == "__main__":
    meta = secrets.token_bytes(32)
    s, e = derive_stealth_pub(meta)
    print(f"meta_pub:    {meta.hex()}")
    print(f"stealth_pub: {s.hex()}")
    print(f"eph_pub:     {e.hex()}")
