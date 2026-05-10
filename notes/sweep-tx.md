# Sweep tx with raw scalar

Standard ed25519 sign-from-seed uses SHA-512(seed) → upper half as nonce.
Our stealth scalars are derived, not seeded. So we use Schnorr-style sign:

    r = SHA-512(rand_prefix ‖ pub ‖ msg) mod L
    R = r·G
    k = SHA-512(R ‖ pub ‖ msg) mod L
    S = (r + k·scalar) mod L
    sig = R ‖ S

The random prefix is a hedge against nonce reuse — each stealth scalar
typically signs at most one sweep, but the hedge is free.
