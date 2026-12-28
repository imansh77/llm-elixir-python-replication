import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    """Test cases for get_reading_duration function."""

    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only(self):
        assert get_reading_duration("   \t\n  ") == 1

    def test_single_word(self):
        assert get_reading_duration("word") == 1

    def test_exactly_200_words(self):
        text = "word " * 200
        assert get_reading_duration(text) == 1

    def test_201_words(self):
        text = "word " * 201
        assert get_reading_duration(text) == 2

    def test_less_than_200_words(self):
        text = "word " * 150
        assert get_reading_duration(text) == 1

    def test_450_words(self):
        text = "word " * 450
        assert get_reading_duration(text) == 3

    def test_large_number_of_words(self):
        text = "word " * 1000
        assert get_reading_duration(text) == 5

    def test_non_latin_characters(self):
        text = "这是一个测试 " * 100  # 100 Chinese words
        assert get_reading_duration(text) == 1

    def test_mixed_whitespace(self):
        text = "word\tword\nword\rword word"
        assert get_reading_duration(text) == 1

    def test_punctuation_marks(self):
        text = "word, word! word? word; word:"
        assert get_reading_duration(text) == 1