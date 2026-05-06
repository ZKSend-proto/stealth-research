# View-key recovery

The recipient receives no direct message about a payment. They scan the
memo program, see ephemeral pubs, and check each:

    for eph_pub in recent_memo_pubs:
        shared = meta_scalar × eph_pub
        tweak  = SHA-512(ver ‖ shared ‖ eph_pub ‖ meta_pub) mod L
        stealth_scalar = (meta_scalar + tweak) mod L
        stealth_pub    = stealth_scalar × G
        if stealth_pub matches a transfer destination in the same tx:
            ✓ this payment is ours

## What the view-key actually is

It's just `meta_scalar` — the private half of the meta keypair. Same key
that signs sweeps. We sometimes call it "view-key" because in normal use
it's only used for scanning (the sweep tx is built and signed offline).

A more elaborate scheme (Monero-style) splits view and spend into two
scalars. For ZKSend the simplification is fine — single key, single point
of failure to back up.

## Scan cost

Per ephemeral: one ed25519 scalar mul, one SHA-512, one more scalar mul.
~250µs on M2. At 1000 ephemerals/day that's 250ms/day. Trivial.
