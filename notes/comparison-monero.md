# Comparison to Monero

Monero uses dual-key stealth addresses (view key + spend key, two scalars).
Our scheme uses a single scalar for both — simpler, smaller backup.

Monero also hides amounts via Pedersen commitments + range proofs.
We don't (yet). See notes/why-no-zk.md.

What we share with Monero:
- One-time receive addresses per payment
- View-key recovery model
- Stealth pub looks like a normal address to everyone except the recipient
