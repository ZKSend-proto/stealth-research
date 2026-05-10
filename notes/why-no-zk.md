# Why no ZK proofs?

The project name says ZK but the protocol uses ECDH, not zk-SNARKs.
Reason: zk-SNARKs would hide amount, but at ~5x cost per tx and a heavy
proving step. For payment unlinkability — what most users actually want —
ECDH is enough.

We may add a zk-SNARK-based amount-hiding layer (nt2: scheme) later.
