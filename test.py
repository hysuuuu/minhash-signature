import requirements


def get_file_signatures(
    file_paths: list[str], length: int, k: int
) -> tuple[tuple[int, ...], ...]:
    signatures = list[tuple[int, ...]]()
    for path in file_paths:
        with open(path, "r") as f:
            text = f.read()
            shingles = requirements.shingle(text, k)
            signature = requirements.compute_min_hash_signature(shingles, length)
            signatures.append(signature)

    return tuple(signatures)


def compare_similarity():
    # Tweak k and signature_length to see how it affects similarity
    k = 5
    signature_length = 16
    sig1, sig2 = get_file_signatures(
        ["files/test1.txt", "files/test2.txt"], signature_length, k
    )

    similarity = requirements.estimate_jaccard(sig1, sig2)
    print(f"Estimated similarity between text1 and text2: {similarity}")

    actual_similarities = [
        1.0,
        1.0,
        1.0,
        1.0,
        0.998941076265529,
        0.24591137941369695,
        0.04787553694652746,
        0.024677846479712197,
        0.015630133890597187,
        0.010104157775570121,
        0.006540559420146896,
        0.004241456204843203,
        0.0027385089916551184,
        0.0017741633332231368,
        0.001146327447183839,
        0.0007425613764005588,
        0.00048073820578096446,
        0.00031260268998365966,
        0.00020204424769024418,
        0.00012751855394959967,
        8.000792078415763e-05,
        5.350393253904162e-05,
        3.750219387834188e-05,
        2.5001175055227597e-05,
        1.600062402433695e-05,
        1.0500362262498056e-05,
        7.000224007168229e-06,
        4.5001372541862525e-06,
        2.500073752175689e-06,
        1.5000442513054136e-06,
    ]
    if 0 <= k < len(actual_similarities):
        print(f"Actual similarity at k = {k}: {actual_similarities[k]:.4}")


def get_similar_files():
    # Tweak parameters until you find all similar files
    # Should run in roughly 10-20 seconds
    k = 6
    signature_length = 128
    num_bands = 4
    similarity_threshold = 0.8

    file_paths = [f"files/file_{i}.txt" for i in range(10_000)]
    signatures = get_file_signatures(file_paths, signature_length, k)

    similar_texts = requirements.find_similar_texts(
        signatures, num_bands, similarity_threshold
    )

    print("Detected similar files out of 10,000 checked:")
    for pair in sorted(similar_texts):
        print(f"    file_{pair[0]}.txt is similar to file_{pair[1]}.txt")

    expected_texts = {
        (195, 2025),
        (1777, 4788),
        (2034, 2369),
        (2503, 2794),
        (3376, 3696),
        (3748, 5425),
        (6619, 8747),
    }

    print("\nExpected similar files:")
    for pair in sorted(expected_texts):
        print(f"    file_{pair[0]}.txt is similar to file_{pair[1]}.txt")


if __name__ == "__main__":
    # Sample tests for you to play with
    compare_similarity()
    print()
    get_similar_files()
