# Trie Autocomplete Project

A production-ready Python implementation of a Trie (prefix tree) data structure with frequency-based autocomplete functionality.

## What is a Trie?

A **Trie** (pronounced "try") is a tree-like data structure used for efficient storage and retrieval of strings. It's particularly useful for:

- **Prefix-based searches**: Finding all words that start with a given prefix
- **Autocomplete**: Suggesting words as users type
- **Spell checking**: Verifying if words exist in a dictionary
- **IP routing**: Longest prefix matching in networking

### How Autocomplete Works

1. **Insert Phase**: Words are inserted into the Trie character by character, with each node representing a character
2. **Frequency Tracking**: Each word stores its frequency count (how often it appears)
3. **Prefix Search**: When a user types a prefix, we navigate to the corresponding node
4. **DFS Collection**: We perform depth-first search to collect all words under that prefix
5. **Top-K Selection**: We use a heap to efficiently select the k most frequent words

## Project Structure

```
trie.ml/
├── trie.py              # Main Trie implementation
├── test_trie.py         # Comprehensive test suite
├── sample_corpus.txt    # Sample word corpus with frequencies
└── README.md            # This file
```

## Features

- **TrieNode Class**: Represents individual nodes with children, end-of-word marker, and frequency counter
- **Trie Class**: Main data structure with insert, search, and suggest operations
- **Frequency-Based Ranking**: Autocomplete suggestions ranked by word popularity
- **Case-Insensitive**: Handles mixed-case input gracefully
- **File Loading**: Build Trie from text corpus files
- **Interactive Demo**: Command-line interface for testing autocomplete

## Installation

### Prerequisites

- **Python 3.8 or higher**
- pip (Python package manager)

### Setup

1. Clone or download this project
2. (Optional) Create a virtual environment: `python -m venv venv` then activate it
3. Install dependencies:

```bash
pip install -r requirements.txt
```

Or install pytest only:

```bash
pip install pytest
```

## Usage

### Running the Main Program

The main program demonstrates Trie functionality with the sample corpus:

```bash
python trie.py
```

This will:
1. Load words from `sample_corpus.txt`
2. Perform search tests
3. Show autocomplete suggestions for various prefixes
4. Launch an interactive autocomplete session

### Using the Trie in Your Code

```python
from trie import Trie

# Create a new Trie
trie = Trie()

# Insert words with optional frequencies
trie.insert("python", freq=100)
trie.insert("programming", freq=75)
trie.insert("program", freq=50)

# Search for exact words
exists = trie.search("python")  # Returns: True

# Get autocomplete suggestions
suggestions = trie.suggest("pro", k=5)
# Returns: ['programming', 'program'] (ordered by frequency)

# Build from file
from trie import build_trie_from_file
trie = build_trie_from_file("sample_corpus.txt")
```

### Corpus File Format

The corpus file should contain one word per line, optionally followed by its frequency:

```
word1
word2 10
word3 25
```

If no frequency is specified, it defaults to 1.

## Running Tests

Run all tests with verbose output:

```bash
pytest test_trie.py -v
```

Run specific test classes:

```bash
pytest test_trie.py::TestTrieInsertion -v
pytest test_trie.py::TestTrieSuggestions -v
```

Run with coverage report:

```bash
pip install pytest-cov
pytest test_trie.py --cov=trie --cov-report=html
```

### Test Coverage

The test suite includes:
- ✅ Node initialization
- ✅ Word insertion (single, multiple, with frequency)
- ✅ Word search (existing, non-existing, prefixes)
- ✅ Autocomplete suggestions
- ✅ Top-k frequency ordering
- ✅ Edge cases (empty strings, long words, special characters)
- ✅ Case insensitivity
- ✅ File loading
- ✅ Performance: correctness under scale (large corpus)

## Complexity Analysis

### Time Complexity

| Operation | Complexity | Explanation |
|-----------|-----------|-------------|
| `insert(word)` | O(m) | m = length of word; traverse/create m nodes |
| `search(word)` | O(m) | m = length of word; traverse m nodes |
| `suggest(prefix, k)` | O(n + m log k) | n = nodes in subtree, m = total words, k = result size |

**Suggest Operation Breakdown:**
- Finding prefix node: O(p) where p = prefix length
- DFS to collect words: O(n) where n = nodes in subtree
- Heap selection of top-k: O(m log k) where m = words found
- Overall: O(p + n + m log k)

### Space Complexity

| Structure | Complexity | Explanation |
|-----------|-----------|-------------|
| Trie storage | O(ALPHABET_SIZE × N × M) | N = number of words, M = average length |
| Optimized | O(total characters) | Shared prefixes reduce space |
| `suggest()` | O(m) | m = words collected during DFS |

**Space Optimization:**
- Shared prefixes mean common word beginnings use the same nodes
- Example: "app", "apple", "apply" share the "app" prefix nodes
- Worst case: All words completely different = O(N × M)
- Best case: All words share prefixes = O(M)

## Design Decisions

### Why DFS for Word Collection?

- **Complete Coverage**: DFS ensures we visit all nodes in the subtree
- **Memory Efficient**: Recursive approach uses call stack efficiently
- **Natural Ordering**: Depth-first traversal builds complete words naturally

### Why heapq.nlargest?

- **Efficiency**: O(m log k) is better than sorting O(m log m) when k << m
- **Built-in**: Python's heapq is optimized and well-tested
- **Simplicity**: One-line solution for top-k selection

### Case Insensitivity

All words are stored in lowercase internally, making searches case-insensitive. This improves user experience for autocomplete.

## Example Output

```
============================================================
Trie Autocomplete Demo
============================================================

1. Building Trie from sample_corpus.txt...
Successfully loaded corpus from sample_corpus.txt

2. Testing word search:
   'python' exists: True
   'programming' exists: True
   'xyz' exists: False

3. Testing autocomplete suggestions:

   Prefix: 'pro'
   Suggestions: ['programming', 'project', 'programmer', 'program', 'progress']

   Prefix: 'py'
   Suggestions: ['python']

   Prefix: 'app'
   Suggestions: ['application', 'app', 'apply', 'apple']

   Prefix: 'data'
   Suggestions: ['database', 'data', 'datascience', 'dataset', 'datatype']
```

## Extending the Project

### Possible Enhancements

1. **Fuzzy Matching**: Handle typos and spelling errors
2. **Persistence**: Save/load Trie to/from disk
3. **Prefix Frequency**: Track how often prefixes are searched
4. **Word Deletion**: Remove words from the Trie
5. **Wildcard Search**: Support patterns like "p*thon"
6. **Multi-language**: Support Unicode and international characters
7. **Compressed Trie**: Use radix tree for space optimization

## License

This project is provided as-is for educational and commercial use.

## Author

Created as a demonstration of Trie data structures and autocomplete systems.

---

**Happy Coding! 🚀**
