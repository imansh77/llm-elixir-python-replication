import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    """Test cases for get_reading_duration function."""

    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only(self):
        assert get_reading_duration("     ") == 1

    def test_single_word(self):
        assert get_reading_duration("hello") == 1

    def test_200_words(self):
        text = "word " * 200
        assert get_reading_duration(text) == 1

    def test_201_words(self):
        text = "word " * 201
        assert get_reading_duration(text) == 2

    def test_400_words(self):
        text = "word " * 400
        assert get_reading_duration(text) == 2

    def test_450_words(self):
        text = "word " * 450
        assert get_reading_duration(text) == 3

    def test_mixed_whitespace(self):
        text = "  word   \t\nword\tword\n  "
        assert get_reading_duration(text) == 1

    def test_non_latin_chars(self):
        text = "你好 こんにちは 안녕하세요"
        assert get_reading_duration(text) == 1

    def test_long_text(self):
        text = "Lorem ipsum dolor sit amet, " * 1000
        expected_minutes = (1000 * 5) / 200
        assert get_reading_duration(text) == max(math.ceil(expected_minutes), 1)