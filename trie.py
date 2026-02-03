"""
Trie (Prefix Tree) Implementation for Text Autocomplete
"""

import heapq
import os
from typing import List, Tuple, Optional


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.frequency = 0


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str, freq: int = 1) -> None:
        if not word:
            return

        node = self.root
        for char in word.lower():
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]

        node.is_end = True
        node.frequency += freq

    def get_frequency(self, word: str) -> int:
        """Return the stored frequency for a complete word (0 if missing)."""
        node = self._find_prefix_node(word)
        if node is None or not node.is_end:
            return 0
        return node.frequency

    def search(self, word: str) -> bool:
        node = self._find_prefix_node(word)
        return node is not None and node.is_end

    def _find_prefix_node(self, prefix: str) -> Optional[TrieNode]:
        if not prefix:
            return self.root

        node = self.root
        for char in prefix.lower():
            if char not in node.children:
                return None
            node = node.children[char]
        return node

    def _dfs_collect_words(self, node: TrieNode, prefix: str, words: List[Tuple[str, int]]) -> None:
        if node.is_end:
            words.append((prefix, node.frequency))

        for char, child_node in node.children.items():
            self._dfs_collect_words(child_node, prefix + char, words)

    def suggest(self, prefix: str, k: int = 5) -> List[str]:
        """Return top-k suggestions ordered by frequency desc, then alpha."""
        return [w for (w, _f) in self.suggest_with_frequencies(prefix, k=k)]

    def suggest_with_frequencies(self, prefix: str, k: int = 5) -> List[Tuple[str, int]]:
        prefix_node = self._find_prefix_node(prefix)
        if prefix_node is None:
            return []

        words = []
        self._dfs_collect_words(prefix_node, prefix.lower(), words)

        # Deterministic ordering: by frequency desc, then alphabetically
        top_k_words = sorted(words, key=lambda x: (-x[1], x[0]))[:k]
        return top_k_words


def build_trie_from_file(filepath: str) -> Trie:
    trie = Trie()

    try:
        resolved_path = filepath
        if not os.path.isabs(resolved_path) and not os.path.exists(resolved_path):
            # If called with a relative path from another cwd, fall back to
            # "same folder as this module", which is where sample_corpus.txt lives.
            module_dir = os.path.dirname(os.path.abspath(__file__))
            candidate = os.path.join(module_dir, filepath)
            if os.path.exists(candidate):
                resolved_path = candidate

        print(f"Loading corpus from: {resolved_path}\n")

        # If the corpus contains duplicates, last occurrence wins (no double-counting).
        corpus: dict[str, int] = {}

        with open(resolved_path, "r", encoding="utf-8") as file:
            for raw_line in file:
                line = raw_line.strip()
                if not line or line.startswith("#"):
                    continue

                parts = line.split()
                word = parts[0]
                freq = int(parts[1]) if len(parts) > 1 else 1
                corpus[word.lower()] = freq

        for word, freq in corpus.items():
            trie.insert(word, freq)

        print("Corpus loaded successfully!\n")

    except FileNotFoundError:
        print(f"Error: File {filepath} not found")
    except Exception as e:
        print(f"Error loading corpus: {e}")

    return trie


if __name__ == "__main__":
    print("=" * 60)
    print("Trie Autocomplete Demo")
    print("=" * 60)

    # ✅ FIX: Always read corpus from same folder as this file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    corpus_path = os.path.join(current_dir, "sample_corpus.txt")

    trie = build_trie_from_file(corpus_path)
    corpus_mtime: float | None = None
    try:
        corpus_mtime = os.path.getmtime(corpus_path)
    except OSError:
        corpus_mtime = None

    print("\nInteractive Autocomplete (type 'quit' to exit)")
    print("=" * 60)

    while True:
        # Auto-reload corpus if sample_corpus.txt changes on disk
        try:
            current_mtime = os.path.getmtime(corpus_path)
        except OSError:
            current_mtime = None

        if current_mtime is not None and corpus_mtime is not None and current_mtime != corpus_mtime:
            print("\nDetected corpus change — reloading...\n")
            trie = build_trie_from_file(corpus_path)
            corpus_mtime = current_mtime

        user_input = input("\nEnter a prefix: ").strip()

        if user_input.lower() == "quit":
            print("Goodbye!")
            break

        suggestions = trie.suggest(user_input, k=5)

        if suggestions:
            print(f"Suggestions for '{user_input}':")
            for i, word in enumerate(suggestions, 1):
                print(f"  {i}. {word}")
        else:
            print(f"No suggestions found for '{user_input}'")
