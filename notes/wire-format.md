# Wire format

```
nt1:<base58(eph_pub_32_bytes)>
```

- `nt1:` prefix — 4 bytes
- base58 encoded 32-byte ed25519 pub — 44 chars
- total: 48 chars per memo

Future: `nt2:` could add view tags or amount commitments.
