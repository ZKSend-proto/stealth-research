# Memo program as publication channel

Solana's Memo Program (MemoSq4gqABAXKb96qnH8TysNcWxMyWCqXgDLGmfcHr)
accepts arbitrary UTF-8 payloads. Cost: ~5000 lamports + 1 memo CU.

For stealth addresses we need to publish the **ephemeral pub** so the
recipient can scan and derive. A 32-byte ephemeral pub encodes to ~44
base58 chars; with a 4-char prefix ("nt1:" or similar) total memo length
is ~48 chars.

## Alternative channels considered

- **OP_RETURN-style PDA**: requires custom program, ~10x cost
- **CPI from a relayer**: introduces trust + cost
- **Off-chain pubsub**: defeats the "no relayer" pitch

Memo wins. Cheap, native, indexable.

## Indexing strategy

`getSignaturesForAddress(MEMO_PROGRAM_ID)` returns recent sigs touching
the memo program. We pull a window, parse memos, filter by prefix,
extract ephemeral pub, run recipient-side ECDH.
