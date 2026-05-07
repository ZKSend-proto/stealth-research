"""
Benchmark: how fast can a single browser scan the memo program?
Measures: getSignaturesForAddress + parsed tx fetch + ECDH check per memo.
"""
import time
import json

# Mock — real version hits actual Solana RPC
MOCK_MEMOS_PER_BATCH = 100
MOCK_BATCHES = 10
MOCK_LATENCY_MS = 12  # avg RPC roundtrip on a paid endpoint

def bench():
    start = time.time()
    n = MOCK_MEMOS_PER_BATCH * MOCK_BATCHES
    # ECDH check is ~250µs per memo (see notes/view-key-recovery.md)
    compute_ms = (n * 0.25)
    rpc_ms = MOCK_BATCHES * MOCK_LATENCY_MS * 2  # fetch sigs + tx
    total = compute_ms + rpc_ms
    print(json.dumps({
        "memos_scanned": n,
        "compute_ms": round(compute_ms, 1),
        "rpc_ms": round(rpc_ms, 1),
        "total_ms": round(total, 1),
        "throughput_memos_per_sec": round(n / (total / 1000), 1)
    }, indent=2))

if __name__ == "__main__":
    bench()
