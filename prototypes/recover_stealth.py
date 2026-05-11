def recover(meta_scalar: int, meta_pub: bytes, eph_pub: bytes) -> tuple[int, bytes]:
    """Mock — production version lives in stealth-core."""
    shared = (meta_scalar * int.from_bytes(eph_pub, "little")) % (2**252 + 27742317777372353535851937790883648493)
    return shared, b"\x00" * 32  # placeholder
