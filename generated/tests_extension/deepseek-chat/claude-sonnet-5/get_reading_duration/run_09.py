import pytest
from implementation import get_reading_duration


class TestGetReadingDuration:
    """Tests for get_reading_duration function."""

    def test_empty_string(self):
        """Test empty string returns 1."""
        assert get_reading_duration("") == 1

    def test_whitespace_only(self):
        """Test string with only whitespace returns 1."""
        assert get_reading_duration("    ") == 1

    def test_single_word(self):
        """Test single word returns 1."""
        assert get_reading_duration("word") == 1

    def test_200_words(self):
        """Test exactly 200 words returns 1."""
        assert get_reading_duration("word " * 199 + "word") == 1

    def test_201_words(self):
        """Test 201 words returns 2."""
        assert get_reading_duration("word " * 200 + "word") == 2

    def test_long_post(self):
        """Test long post with 450 words returns 3."""
        assert get_reading_duration("word " * 450) == 3

    def test_multiple_spaces_between_words(self):
        """Test words separated by multiple spaces are counted correctly."""
        assert get_reading_duration("word    word") == 1

    def test_newlines(self):
        """Test newlines are treated as whitespace."""
        assert get_reading_duration("word\nword\nword") == 1

    def test_mixed_whitespace(self):
        """Test mixed whitespace characters are handled."""
        assert get_reading_duration("word \t word \n word") == 1

    def test_non_latin_characters(self):
        """Test non-latin characters are counted as words."""
        assert get_reading_duration("中文 日本語") == 1