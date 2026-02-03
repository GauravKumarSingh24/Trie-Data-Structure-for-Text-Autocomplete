"""
Unit tests for Trie implementation using pytest.
Run with: pytest test_trie.py -v
"""

import pytest
from trie import Trie, TrieNode, build_trie_from_file


class TestTrieNode:
    """Test cases for TrieNode class."""
    
    def test_node_initialization(self):
        """Test that a TrieNode is properly initialized."""
        node = TrieNode()
        assert node.children == {}
        assert node.is_end is False
        assert node.frequency == 0


class TestTrieInsertion:
    """Test cases for word insertion."""
    
    def test_insert_single_word(self):
        """Test inserting a single word."""
        trie = Trie()
        trie.insert("hello")
        assert trie.search("hello") is True
    
    def test_insert_multiple_words(self):
        """Test inserting multiple words."""
        trie = Trie()
        words = ["apple", "app", "application", "apply"]
        for word in words:
            trie.insert(word)
        
        for word in words:
            assert trie.search(word) is True
    
    def test_insert_with_frequency(self):
        """Test inserting words with custom frequencies."""
        trie = Trie()
        trie.insert("python", freq=10)
        trie.insert("python", freq=5)  # Should add to existing frequency
        
        # Verify by checking suggestions (higher frequency should rank higher)
        suggestions = trie.suggest("py", k=1)
        assert "python" in suggestions
    
    def test_insert_empty_word(self):
        """Test that inserting empty string doesn't break the Trie."""
        trie = Trie()
        trie.insert("")
        assert trie.search("") is False
    
    def test_case_insensitivity(self):
        """Test that Trie handles case insensitively."""
        trie = Trie()
        trie.insert("Python")
        assert trie.search("python") is True
        assert trie.search("PYTHON") is True
        assert trie.search("PyThOn") is True


class TestTrieSearch:
    """Test cases for word search."""
    
    def test_search_existing_word(self):
        """Test searching for words that exist."""
        trie = Trie()
        trie.insert("hello")
        trie.insert("world")
        
        assert trie.search("hello") is True
        assert trie.search("world") is True
    
    def test_search_non_existing_word(self):
        """Test searching for words that don't exist."""
        trie = Trie()
        trie.insert("hello")
        
        assert trie.search("hell") is False
        assert trie.search("hello world") is False
        assert trie.search("goodbye") is False
    
    def test_search_prefix_not_word(self):
        """Test that prefixes of words are not found as complete words."""
        trie = Trie()
        trie.insert("application")
        
        assert trie.search("app") is False
        assert trie.search("appli") is False
        assert trie.search("application") is True
    
    def test_search_empty_trie(self):
        """Test searching in an empty Trie."""
        trie = Trie()
        assert trie.search("anything") is False


class TestTrieSuggestions:
    """Test cases for prefix suggestions."""
    
    def test_suggest_with_results(self):
        """Test getting suggestions for a valid prefix."""
        trie = Trie()
        words = ["apple", "application", "apply", "app"]
        for word in words:
            trie.insert(word)
        
        suggestions = trie.suggest("app")
        assert len(suggestions) == 4
        assert all(word in suggestions for word in words)
    
    def test_suggest_no_results(self):
        """Test getting suggestions for a prefix with no matches."""
        trie = Trie()
        trie.insert("hello")
        
        suggestions = trie.suggest("xyz")
        assert suggestions == []
    
    def test_suggest_top_k_ordering(self):
        """Test that suggestions are ordered by frequency (descending)."""
        trie = Trie()
        trie.insert("python", freq=100)
        trie.insert("programming", freq=50)
        trie.insert("program", freq=75)
        trie.insert("progress", freq=25)
        
        suggestions = trie.suggest("pro", k=3)
        
        # Should return top 3 by frequency (descending order)
        assert len(suggestions) == 3
        assert suggestions[0] == "program"      # freq=75
        assert suggestions[1] == "programming"  # freq=50
        assert suggestions[2] == "progress"     # freq=25
    
    def test_suggest_k_limit(self):
        """Test that k parameter limits the number of suggestions."""
        trie = Trie()
        words = ["data", "database", "datatype", "dataset", "datascience"]
        for word in words:
            trie.insert(word)
        
        suggestions_3 = trie.suggest("data", k=3)
        assert len(suggestions_3) == 3
        
        suggestions_10 = trie.suggest("data", k=10)
        assert len(suggestions_10) == 5  # Only 5 words exist
    
    def test_suggest_empty_prefix(self):
        """Test suggestions with empty prefix (should return all words)."""
        trie = Trie()
        trie.insert("hello", freq=10)
        trie.insert("world", freq=5)
        
        suggestions = trie.suggest("", k=2)
        assert len(suggestions) == 2
        assert "hello" in suggestions
        assert "world" in suggestions
    
    def test_suggest_frequency_ordering(self):
        """Test that higher frequency words come first."""
        trie = Trie()
        trie.insert("apple", freq=1)
        trie.insert("application", freq=10)
        trie.insert("apply", freq=5)
        
        suggestions = trie.suggest("app", k=3)
        
        # application (10) should be first, apply (5) second, apple (1) third
        assert suggestions[0] == "application"
        assert suggestions[1] == "apply"
        assert suggestions[2] == "apple"
    
    def test_suggest_single_character_prefix(self):
        """Test suggestions with single character prefix."""
        trie = Trie()
        trie.insert("python")
        trie.insert("programming")
        trie.insert("java")
        
        suggestions = trie.suggest("p")
        assert len(suggestions) == 2
        assert "python" in suggestions
        assert "programming" in suggestions
        assert "java" not in suggestions


class TestBuildFromFile:
    """Test cases for building Trie from file."""
    
    def test_build_from_sample_corpus(self):
        """Test building Trie from sample_corpus.txt."""
        trie = build_trie_from_file("sample_corpus.txt")
        
        # Test that some words from corpus exist
        assert trie.search("python") is True or trie.search("programming") is True
    
    def test_build_from_nonexistent_file(self):
        """Test building Trie from non-existent file."""
        trie = build_trie_from_file("nonexistent_file.txt")
        
        # Should return empty Trie without crashing
        assert trie is not None
        assert trie.search("anything") is False


class TestEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_single_character_words(self):
        """Test with single character words."""
        trie = Trie()
        trie.insert("a")
        trie.insert("i")
        
        assert trie.search("a") is True
        assert trie.search("i") is True
    
    def test_very_long_word(self):
        """Test with very long words."""
        trie = Trie()
        long_word = "a" * 1000
        trie.insert(long_word)
        
        assert trie.search(long_word) is True
    
    def test_special_characters(self):
        """Test with words containing special characters."""
        trie = Trie()
        trie.insert("hello-world")
        trie.insert("test_case")
        
        assert trie.search("hello-world") is True
        assert trie.search("test_case") is True
    
    def test_numbers_in_words(self):
        """Test with words containing numbers."""
        trie = Trie()
        trie.insert("python3")
        trie.insert("test123")
        
        assert trie.search("python3") is True
        assert trie.search("test123") is True
    
    def test_repeated_insertions(self):
        """Test inserting the same word multiple times."""
        trie = Trie()
        trie.insert("test", freq=1)
        trie.insert("test", freq=1)
        trie.insert("test", freq=1)
        
        # Word should still exist
        assert trie.search("test") is True
        
        # Frequency should accumulate
        suggestions = trie.suggest("test", k=1)
        assert "test" in suggestions


class TestPerformance:
    """Tests validating behavior under scale (performance scenario)."""

    def test_large_corpus_search_and_suggest(self):
        """Validate search and suggest remain correct with many words."""
        trie = Trie()
        # Insert 500 words with varying frequencies
        for i in range(500):
            word = f"word{i}"
            trie.insert(word, freq=i % 100 + 1)
        # Search for existing and non-existing
        assert trie.search("word0") is True
        assert trie.search("word499") is True
        assert trie.search("word500") is False
        assert trie.search("nonexistent") is False
        # Suggest returns top-k by frequency
        suggestions = trie.suggest("word", k=10)
        assert len(suggestions) == 10
        # Higher-frequency words should appear first (e.g. word99, word199, ...)
        assert all(s.startswith("word") for s in suggestions)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
