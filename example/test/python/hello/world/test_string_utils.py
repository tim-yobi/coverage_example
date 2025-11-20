"""Tests for string_utils module."""

from example.python.hello.world import string_utils


class TestStringUtils:
    """Test cases for StringUtils functions."""

    def test_reverse(self):
        """Test reverse function."""
        assert string_utils.reverse("hello") == "olleh"
        assert string_utils.reverse("world") == "dlrow"
        assert string_utils.reverse("") == ""
        assert string_utils.reverse("a") == "a"

    def test_is_palindrome(self):
        """Test is_palindrome function."""
        assert string_utils.is_palindrome("racecar") is True
        assert string_utils.is_palindrome("A man a plan a canal Panama") is True
        assert string_utils.is_palindrome("race a car") is False
        assert string_utils.is_palindrome("hello") is False
        assert string_utils.is_palindrome("Madam") is True
        assert string_utils.is_palindrome("") is True

    def test_count_words(self):
        """Test count_words function."""
        assert string_utils.count_words("hello world") == 2
        assert string_utils.count_words("one two three four") == 4
        assert string_utils.count_words("") == 0
        assert string_utils.count_words("   ") == 0
        assert string_utils.count_words("single") == 1
        assert string_utils.count_words("  multiple   spaces   between  ") == 3

    def test_capitalize_words(self):
        """Test capitalize_words function."""
        assert string_utils.capitalize_words("hello world") == "Hello World"
        assert string_utils.capitalize_words("UPPER CASE") == "Upper Case"
        assert string_utils.capitalize_words("mixed CaSe") == "Mixed Case"
        assert string_utils.capitalize_words("") == ""

    def test_find_longest_word(self):
        """Test find_longest_word function."""
        assert string_utils.find_longest_word("hello world") == "hello"  # first if tie
        assert string_utils.find_longest_word("short longer longest") == "longest"
        assert string_utils.find_longest_word("a") == "a"
        assert string_utils.find_longest_word("") == ""

    def test_count_vowels(self):
        """Test count_vowels function."""
        assert string_utils.count_vowels("hello") == 2
        assert string_utils.count_vowels("HELLO") == 2
        assert string_utils.count_vowels("aeiou") == 5
        assert string_utils.count_vowels("bcdfg") == 0
        assert string_utils.count_vowels("") == 0

    def test_remove_duplicates(self):
        """Test remove_duplicates function."""
        assert string_utils.remove_duplicates(["a", "b", "a", "c", "b"]) == ["a", "b", "c"]
        assert string_utils.remove_duplicates(["hello", "world", "hello"]) == ["hello", "world"]
        assert string_utils.remove_duplicates([]) == []
        assert string_utils.remove_duplicates(["unique"]) == ["unique"]
