def rabin_karp_search(text, pattern, prime=101):

    n = len(text)
    m = len(pattern)

    d = 256

    pattern_hash = 0
    text_hash = 0

    h = 1

    results = []

    for i in range(m - 1):
        h = (h * d) % prime

    for i in range(m):
        pattern_hash = (d * pattern_hash + ord(pattern[i])) % prime
        text_hash = (d * text_hash + ord(text[i])) % prime

    for i in range(n - m + 1):

        if pattern_hash == text_hash:

            match = True

            for j in range(m):
                if text[i + j] != pattern[j]:
                    match = False
                    break

            if match:
                results.append(i)

        if i < n - m:

            text_hash = (
                d * (text_hash - ord(text[i]) * h)
                + ord(text[i + m])
            ) % prime

            if text_hash < 0:
                text_hash += prime

    return results