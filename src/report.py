import os


def generate_report(similarity, matched_words):

    os.makedirs("outputs", exist_ok=True)

    report_path = "outputs/report.txt"

    with open(report_path, "w", encoding="utf-8") as file:

        file.write("===== PLAGIARISM REPORT =====\n\n")

        file.write(
            f"Plagiarism Percentage: {similarity}%\n\n"
        )

        file.write("Matched Words:\n\n")

        for word in sorted(matched_words):
            file.write(word + "\n")

    return report_path