# requirements.py

# IMPORTANT: This file contains important information, please read to be sure
#            you implement the required functions correctly.

# def shingle(text: str, k: int) -> set[str]:
# 	raise NotImplementedError

# def compute_min_hash_signature(shingles: set[str], length: int) -> tuple[int, ...]:
# 	raise NotImplementedError

# def estimate_jaccard(signature1: tuple[int, ...], signature2: tuple[int, ...]) -> float:
# 	raise NotImplementedError

# def find_similar_texts(signatures: tuple[tuple[int, ...], ...], num_bands: int, threshold: float) -> set[tuple[int, int]]:
# 	raise NotImplementedError


# You must implement four functions to obtain full credit.
# 1. shingle(text: str, k: int) -> set[str]
#
#    - Should return a set of all unique k-word singles in the text.
#    - For example, "a rose is a rose is a rose" with k = 3 would return
#        {"a rose is", "rose is a", "is a rose"}
#    - Acceptable running time: O(n * k)
#    - Worth 15 points
from min_hash import shingle  # type: ignore

# 2. compute_min_hash_signature(shingles: set[str], length: int) -> tuple[int, ...]
#
#    For this function, you have two approaches you could take:
#
#    a. Implement the original version using length-many hash functions (aka
#    permutations), eligible for half the points (15)
#       - For each hash function, compute the hash of each shingle and take the
#         minimum to form the signature
#       - This method has strong theoretical guarantees, but is computationally
#         expensive because hashing is expensive.
#       - You MUST use the provided utilities.get_all_hashes function to obtain
#         the hashes. This will require pip installing xxhash, which is a fast
#         non-cryptographic hash function which produces good quality hashes
#         with good distributions very efficiently.
#       - Acceptable running time: O(n * length)
#
#    b. Implement a One Permutation Hash (OPH) version, eligible for the full 30
#    points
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
#       - See this paper for a formal definition:
#         https://proceedings.mlr.press/v32/shrivastava14.pdf
#       - If implemented, set IMPLEMENTED_OPH_SIGNATURE = True
from min_hash import compute_min_hash_signature  # type: ignore

IMPLEMENTED_OPH_SIGNATURE = True

# 3. estimate_jaccard(signature1: tuple[int, ...], signature2: tuple[int, ...]) -> float
#
#    - Should return the estimated Jaccard similarity between two MinHash
#      signatures, as described in lecture.
#    - Acceptable running time: O(length)
#    - Worth 15 points
from min_hash import estimate_jaccard  # type: ignore

# 4. find_similar_texts(signatures: tuple[tuple[int, ...], ...], num_bands: int,
#    threshold: float) -> set[tuple[int, int]]
#
#    - This is the textbook example of the power of minhashing.
#
#    - Explanation of algorithm:
#    - Let's say we are comparing N documents, each of length n.
#    - Without minhashing, and by using estimate_jaccard, it takes us O(n) time
#      to compare two documents, or O(N^2 * n) time to compare all pairs of
#      documents. This is terrible, because both N and n can be very large.
#    - Using minhashing, we can represent each document by a much shorter
#      signature of length 'length', and so it would take O(N^2 * length) time
#      to compare all pairs of documents. While this is an improvement, recall
#      that N can be large (1 million documents) so N^2 can be prohibitively
#      large (1 trillion comparisons!). Such an approach would earn very little
#      credit.
#    - To receive full credit, you will need to implement this function in only
#      O(N * length) time using a technique called "locality-sensitive hashing"
#      (LSH).
#    - Don't worry, this is easier than it sounds!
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
#
#    - Important implementation details:
#    - All matches should be returned as pairs of document indices (i, j) where
#      i < j.
#    - Implementations taking longer than O(N * length) will not receive full
#      credit.
#    - For a textbook explanation, see:
#      http://infolab.stanford.edu/~ullman/mmds/ch3.pdf#page=16.61
from min_hash import find_similar_texts  # type: ignore

# Feel free to comment out any lines before your algorithms are implemented.

# Details about Gradescope submission:

# - No file should include anything outside of standard Python libraries.
# - Functions should be tested using Python 3.6+ on a Linux environment.
# - The submission should either be the files themselves, or a zip file not containing any directories.

# Note:
#  While you may rename the files, please ensure that the function names remain
#  unchanged.
