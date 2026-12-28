import pytest
from implementation import get_reading_duration


class TestGetReadingDuration:
    """Tests for get_reading_duration function."""

    def test_empty_string(self):
        """Test that empty string returns 1 minute."""
        assert get_reading_duration("") == 1

    def test_whitespace_only(self):
        """Test that strings with only whitespace return 1 minute."""
        assert get_reading_duration("    ") == 1
        assert get_reading_duration("\t\n\r") == 1

    def test_single_word(self):
        """Test that a single word returns 1 minute."""
        assert get_reading_duration("hello") == 1

    def test_exactly_200_words(self):
        """Test that exactly 200 words returns 1 minute."""
        body = "word " * 199 + "word"  # 200 words
        assert get_reading_duration(body) == 1

    def test_201_words(self):
        """Test that 201 words returns 2 minutes."""
        body = "word " * 200 + "word"  # 201 words
        assert get_reading_duration(body) == 2

    def test_long_post(self):
        """Test that a long post returns correct minutes."""
        body = "word " * 450  # 450 words
        assert get_reading_duration(body) == 3

    def test_non_latin_characters(self):
        """Test that non-latin characters are counted as words."""
        body = "你好 こんにちは 안녕하세요"
        assert get_reading_duration(body) == 1

    def test_mixed_whitespace(self):
        """Test that mixed whitespace is handled correctly."""
        body = "word1\tword2\nword3\rword4  word5"
        assert get_reading_duration(body) == 1

    def test_minimum_one_minute(self):
        """Test that result is always at least 1 minute."""
        assert get_reading_duration("a") == 1