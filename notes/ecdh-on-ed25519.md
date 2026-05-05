# ECDH on ed25519

Solana uses ed25519 (Edwards curve) for transaction signing. Curve25519
ECDH is defined on the Montgomery form. The two are birationally equivalent —
each ed25519 point has a unique Montgomery counterpart.

## Why this matters

Stealth address derivation (ERC-5564 shape) needs ECDH to compute a shared
secret between sender ephemeral and recipient meta-key. We don't actually
need to convert to Montgomery — scalar multiplication on the Edwards curve
gives the same shared point (just a different encoding).

## Practical recipe

  shared = eph_scalar × meta_pub_edwards     # one extended-point mul
  tweak  = SHA-512(ver ‖ shared ‖ eph_pub ‖ meta_pub) mod L
  stealth_pub = meta_pub + tweak·G

This avoids the Montgomery conversion entirely. Single curve, single API.

## Cost

One point multiplication for the shared, one for the tweak·G, one point
addition. ~150µs end-to-end on M2 in @noble/curves.
