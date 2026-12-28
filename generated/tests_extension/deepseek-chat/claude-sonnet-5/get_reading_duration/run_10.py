import pytest
from implementation import get_reading_duration


class TestGetReadingDuration:
    """Tests for get_reading_duration function."""

    def test_empty_string(self):
        """Test that empty string returns 1 minute."""
        assert get_reading_duration("") == 1

    def test_whitespace_only(self):
        """Test that whitespace-only string returns 1 minute."""
        assert get_reading_duration("     ") == 1

    def test_single_word(self):
        """Test that a single word returns 1 minute."""
        assert get_reading_duration("word") == 1

    def test_exact_word_threshold(self):
        """Test exact threshold for 1 minute (200 words)."""
        assert get_reading_duration("word " * 200) == 1

    def test_just_above_threshold(self):
        """Test just above threshold rounds up to 2 minutes."""
        assert get_reading_duration("word " * 201) == 2

    def test_long_post(self):
        """Test longer post with 450 words returns 3 minutes."""
        assert get_reading_duration("word " * 450) == 3

    def test_non_latin_chars(self):
        """Test that non-latin characters are counted as words."""
        assert get_reading_duration("中文 日本語 Español") == 1

    def test_mixed_whitespace(self):
        """Test with mixed whitespace characters."""
        assert get_reading_duration("word\tword\nword\rword") == 1

    def test_minimum_one_minute(self):
        """Test that result is never less than 1 minute."""
        assert get_reading_duration("a") == 1