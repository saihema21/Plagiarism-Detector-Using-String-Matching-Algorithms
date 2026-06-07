def naive_match(original_text, submitted_text):
    original_words = original_text.split()
    submitted_words = submitted_text.split()

    matches = []

    for word in submitted_words:
        if word in original_words:
            matches.append(word)

    return matches