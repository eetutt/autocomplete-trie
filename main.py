from trie import Trie
from dataset_loader import load_words


def build_trie(dataset_path):
    """
    Construct the trie from the dataset.

    Building the trie once at startup ensures that autocomplete
    queries later run in ms.
    """

    trie = Trie()

    word_freq = load_words(dataset_path)

    for word, freq in word_freq.items():
        trie.insert(word, freq)

    return trie


def run_cli(trie):
    #Simple interactive interface for testing autocomplete.
    print("Autocomplete engine ready.")
    print("Type a prefix (or 'exit'):\n")

    while True:
        prefix = input("> ").strip().lower()

        if prefix == "exit":
            break

        suggestions = trie.autocomplete(prefix, k=5)

        if not suggestions:
            print("No suggestions.\n")
        else:
            print("Suggestions:")
            for s in suggestions:
                print(" ", s)
            print()


def main():
    dataset_path = "data/google-10000-english.txt"
    trie = build_trie(dataset_path)
    run_cli(trie)


if __name__ == "__main__":
    main()