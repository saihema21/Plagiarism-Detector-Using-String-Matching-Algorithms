from src.preprocess import read_file, clean_text
from src.naive_match import naive_match
from src.kmp import kmp_search
from src.rabin_karp import rabin_karp_search
from src.similarity import calculate_similarity
from src.report import generate_report


def main():

    # Read files
    original_text = read_file("documents/original.txt")
    submitted_text = read_file("documents/submitted.txt")

    # Clean text
    clean_original = clean_text(original_text)
    clean_submitted = clean_text(submitted_text)

    print("\n===== ORIGINAL DOCUMENT =====\n")
    print(clean_original)

    print("\n===== SUBMITTED DOCUMENT =====\n")
    print(clean_submitted)

    # Naive Matching
    matches = naive_match(
        clean_original,
        clean_submitted
    )

    print("\n===== MATCHED WORDS =====\n")

    for word in sorted(set(matches)):
        print(word)

    print(f"\nTotal Matched Words: {len(matches)}")

    # Pattern Search
    pattern = "string matching"

    # KMP
    kmp_positions = kmp_search(
        clean_original,
        pattern
    )

    print("\n===== KMP SEARCH RESULT =====")

    if kmp_positions:
        print("Found at positions:", kmp_positions)
    else:
        print("Pattern not found")

    # Rabin-Karp
    rk_positions = rabin_karp_search(
        clean_original,
        pattern
    )

    print("\n===== RABIN-KARP RESULT =====")

    if rk_positions:
        print("Found at positions:", rk_positions)
    else:
        print("Pattern not found")

    # Similarity Calculation
    similarity, matched_words = calculate_similarity(
        clean_original,
        clean_submitted
    )

    print("\n===== PLAGIARISM ANALYSIS =====")
    print(
        f"\nPlagiarism Percentage: {similarity}%"
    )

    print("\nMatched Unique Words:")

    for word in sorted(matched_words):
        print(word)

    # Generate Report
    report_path = generate_report(
        similarity,
        matched_words
    )

    print(
        f"\nReport Generated Successfully: {report_path}"
    )


if __name__ == "__main__":
    main()