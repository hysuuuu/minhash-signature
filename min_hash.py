# min_hash.py

from inspect import signature
from itertools import count
import utilities  # may be useful


#    - Should return a set of all unique k-word singles in the text.
#    - For example, "a rose is a rose is a rose" with k = 3 would return
#        {"a rose is", "rose is a", "is a rose"}
def shingle(text: str, k: int) -> set[str]:
    words = text.split()
    shingles = set()
    for i in range(len(words) - k + 1):
        shingle = " ".join(words[i : i + k])
        shingles.add(shingle)
    return shingles


#       - This method uses a single hash function and partitions the hash space
#         into buckets.
#       - The signature is the minimum hash from each bucket.
#       - For example, if each bucket has size 100, the signature will be made
#         of the smallest hash, the smallest hash >= 100, the smallest hash >=
#         200, etc.
#       - The bucket size 2 ** utilities.HASH_LENGTH // length in order to
#         ensure that each bucket has a roughly equal number of hashes.
#       - This method also has strong theoretical guarantees, and is much more
#         efficient.
#       - You MUST use the provided utilities.get_hash function to obtain each
#         hash.
#       - Acceptable running time: O(n + length)
def compute_min_hash_signature(shingles: set[str], length: int) -> tuple[int, ...]:
    signature = [utilities.MAX_HASH] * length
    bucket_size = (2**utilities.HASH_LENGTH) // length
    if bucket_size == 0:
        bucket_size = 1

    for s in shingles:
        h = utilities.get_hash(s)
        bucket_idx = h // bucket_size

        # If the hash falls within the valid range of buckets (0 to length-1),
        # update the minimum for that bucket.
        if bucket_idx < length:
            if h < signature[bucket_idx]:
                signature[bucket_idx] = h

    return tuple(signature)


#    - Should return the estimated Jaccard similarity between two MinHash
#      signatures, as described in lecture.
def estimate_jaccard(signature1: tuple[int, ...], signature2: tuple[int, ...]) -> float:
    if len(signature1) != len(signature2):
        raise ValueError("Signatures' lengths not matching")
    if len(signature1) == 0:
        return 0.0

    count = 0
    for i in range(len(signature1)):
        if signature1[i] == signature2[i]:
            count += 1
    return count / len(signature1)


#    - First, we split the signature into 'num_bands' bands of equal size.
#    - For example, if the document 7's signature was: [5, 2, 8, 1, 4, 7, 6, 9, 3],
#      if num_bands = 3, we would split it into: [5, 2, 8], [1, 4, 7], [6, 9, 3]
#      Then, we would say our document index (7) to bucket [5, 2, 8], [1, 4, 7],
#      etc., i.e., buckets[[5, 2, 8]] = [7].
#    - Now let's say document 12's signature is: [5, 2, 8, 1, 4, 1, 6, 9, 9]
#      We would say our document index (12) to bucket [5, 2, 8], [1, 4, 1],
#      etc., i.e., buckets[[5, 2, 8]] = [7, 12].
#    - After processing all documents, we can find similar texts by looking
#      for documents that share the same bucket (collisions).
#    - If two documents share a bucket, it is very likely they are similar.
#    - Now, instead of using estimate_jaccard between all pairs of documents, we
#      can only use it between documents that share a bucket.
#    - This significantly reduces the number of comparisons we need to make, and
#      assuming that the number of collisions is small, the runtime is dominated
#      by the preprocessing time, O(N * length).
def find_similar_texts(
    signatures: tuple[tuple[int, ...], ...], num_bands: int, threshold: float
) -> set[tuple[int, int]]:
    if not signatures:
        return set()

    sig_length = len(signatures[0])
    rows_per_band = sig_length // num_bands

    candidate_pairs = set()

    # 1. LSH PASS: Identify candidates (O(N * length))
    # Iterate through each band
    for band_idx in range(num_bands):
        start_row = band_idx * rows_per_band
        end_row = start_row + rows_per_band

        buckets = {}

        for doc_id, sig in enumerate(signatures):
            band_chunk = sig[start_row:end_row]

            if band_chunk not in buckets:
                buckets[band_chunk] = []
            buckets[band_chunk].append(doc_id)

        # Check buckets for collisions
        for doc_list in buckets.values():
            if len(doc_list) > 1:
                # If multiple docs landed in the same bucket, they are candidates.
                # Generate all pairs (i, j) where i < j
                for i in range(len(doc_list)):
                    for j in range(i + 1, len(doc_list)):
                        # Sort indices to ensure (i, j) format where i < j
                        pair = tuple(sorted((doc_list[i], doc_list[j])))
                        candidate_pairs.add(pair)

    result_pairs = set()
    for doc1, doc2 in candidate_pairs:
        sim = estimate_jaccard(signatures[doc1], signatures[doc2])
        if sim >= threshold:
            result_pairs.add((doc1, doc2))

    return result_pairs
