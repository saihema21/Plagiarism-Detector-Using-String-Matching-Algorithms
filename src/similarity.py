def calculate_similarity(original_text, submitted_text):

    original_words = set(original_text.split())
    submitted_words = set(submitted_text.split())

    matched_words = original_words.intersection(submitted_words)

    if len(submitted_words) == 0:
        return 0, matched_words

    percentage = (
        len(matched_words) / len(submitted_words)
    ) * 100

    return round(percentage, 2), matched_words