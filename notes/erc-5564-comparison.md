# ERC-5564 (Ethereum) vs our Solana port

ERC-5564 defines stealth addresses for Ethereum using secp256k1. The
math shape is identical:

  ETH:  stealth = meta + H(s ‖ R ‖ M) · G_secp
  SOL:  stealth = meta + H(s ‖ R ‖ M) · G_ed

Differences:

| | ERC-5564 | Our port |
|---|---|---|
| Curve | secp256k1 | ed25519 (Edwards form) |
| Hash | keccak-256 | SHA-512 |
| Address encoding | EOA (160-bit) | 32-byte ed25519 pub |
| Publication | on-chain announcer contract | memo program |
| View tags | optional 1-byte hint | not used (scan is cheap) |
| Scheme version | v0 | "nt1:" prefix |

## Why we skip view tags

ERC-5564 adds a 1-byte "view tag" — first byte of the shared secret —
to let scanners cheaply reject most ephemerals before doing the full
recovery. We measured: at ~1000 ephemerals/day per memo, full scan
is 250ms. View tags would save ~95% of that = 240ms. Not worth the
extra wire byte.

If memo volume grows 100x we'll add view tags as "nt2:" prefix.
