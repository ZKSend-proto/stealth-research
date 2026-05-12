"""
Skeleton for the memo indexer — pulls recent nt1: memos.
Real version: stealth-scanner (vercel edge function).
"""
MEMO_PROGRAM = "MemoSq4gqABAXKb96qnH8TysNcWxMyWCqXgDLGmfcHr"

def recent_memos(rpc_url: str, limit: int = 100):
    # Mock
    return [{"sig": "MOCK", "memo": "nt1:abcdef"}]
