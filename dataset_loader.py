def load_words(filepath):
    """
    Load words from a text file.

    The dataset contains one word per line. Frequencies are assigned
    using a simple heuristic: words appearing earlier in the list
    receive higher frequency values. This approximates real-world
    word frequency distributions without requiring a separate corpus.
    """

    words = []

    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            word = line.strip().lower()

            if word:
                words.append(word)

    frequencies = {}

    total = len(words)

    for i, word in enumerate(words):
        frequencies[word] = total - i
    return frequencies