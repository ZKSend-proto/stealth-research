import base58

def parse_memo(memo: str) -> bytes | None:
    if not memo.startswith("nt1:"):
        return None
    try:
        body = base58.b58decode(memo[4:].strip())
        return body if len(body) == 32 else None
    except Exception:
        return None
