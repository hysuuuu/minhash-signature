# utilities.py

import xxhash

HASH_LENGTH = 64
MAX_HASH = 2**HASH_LENGTH - 1

# Use if implementing naive many-permutation signature, eligible for up to 15 pts
def get_all_hashes(s: str, num_hashes: int) -> tuple[int, ...]:
	s_bytes = s.encode('ascii')

	h1 = xxhash.xxh64(s_bytes, seed=0).intdigest()
	h2 = xxhash.xxh64(s_bytes, seed=1).intdigest()

	return tuple((h1 + i * h2) & MAX_HASH for i in range(num_hashes))

# Use if implementing one-permutation hash signature, eligible for up to 30 pts
def get_hash(s: str) -> int:
	s_bytes = s.encode('ascii')
	return xxhash.xxh64(s_bytes).intdigest()
