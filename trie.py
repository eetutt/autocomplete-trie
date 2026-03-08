from collections import defaultdict
import heapq

"""
Osat kommenteista ovat Google AI:n tekemiä, koska ne selitykset ovat tulleet,
kun olen hakenut hakenut tuloksia.

Tämän tiedoston pohja on lainaus seuraavan sivuston koodista. Esim. TrieNode & Trie
https://www.geeksforgeeks.org/dsa/auto-complete-feature-using-trie/
"""


class TrieNode:
    """
    A node in the prefix tree.

    Each node represents a prefix of one or more words.
    Children are stored in a dictionary for O(1) character transitions.
    """

    def __init__(self):
        self.children = {}
        self.is_word = False
        self.frequency = 0


class Trie:
    """
    Trie implementation optimized for prefix search.

    Words are stored character-by-character so that words sharing
    prefixes reuse the same path in memory. This enables very fast
    autocomplete queries.
    """

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word, frequency=1):
        """
        Insert a word into the trie.

        Frequency represents how common the word is and is later used
        to rank autocomplete suggestions.
        """
        node = self.root

        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()

            node = node.children[ch]

        node.is_word = True
        node.frequency += frequency

    def _find_prefix_node(self, prefix):
        """
        Traverse the trie to the node representing the prefix.

        If traversal fails, the prefix does not exist in the dataset.
        """
        node = self.root

        for ch in prefix:
            if ch not in node.children:
                return None
            node = node.children[ch]

        return node

    def autocomplete(self, prefix, k=5):
        """
        Return the top-k most frequent words starting with prefix.

        Explore the subtree under the prefix node and maintain a
        small heap containing the k best candidates.
        """
        start_node = self._find_prefix_node(prefix)

        if start_node is None:
            return []

        heap = []

        def dfs(node, current_word):
            """
            Depth-first traversal of the subtree.

            DFS is used because it is simple and memory-efficient for
            exploring all possible completions under a prefix.
            """
            if node.is_word:
                heapq.heappush(heap, (node.frequency, current_word))

                # Keep only top-k suggestions
                if len(heap) > k:
                    heapq.heappop(heap)

            for ch, child in node.children.items():
                dfs(child, current_word + ch)

        dfs(start_node, prefix)

        # Highest frequency first
        results = sorted(heap, key=lambda x: -x[0])

        return [word for _, word in results]