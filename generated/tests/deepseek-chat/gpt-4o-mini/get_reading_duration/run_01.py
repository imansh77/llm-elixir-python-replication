import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only(self):
        assert get_reading_duration("  \t \n   ") == 1

    def test_single_word(self):
        assert get_reading_duration("word") == 1

    def test_exactly_200_words(self):
        assert get_reading_duration("word " * 199 + "word") == 1

    def test_201_words(self):
        assert get_reading_duration("word " * 200 + "word") == 2

    def test_450_words(self):
        assert get_reading_duration("word " * 449 + "word") == 3

    def test_non_latin_characters(self):
        assert get_reading_duration("这是一个测试 这也是一个测试") == 1

    def test_long_text_with_different_whitespace(self):
        text = "This\nis\t a  test " * 50  # 200 words with mixed whitespace
        assert get_reading_duration(text) == 1