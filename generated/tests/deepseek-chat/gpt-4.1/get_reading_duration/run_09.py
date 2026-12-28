import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only(self):
        assert get_reading_duration("    ") == 1

    def test_short_post(self):
        assert get_reading_duration("Short post") == 1

    def test_exactly_200_words(self):
        words = "word " * 200
        assert get_reading_duration(words) == 1

    def test_201_words(self):
        words = "word " * 201
        assert get_reading_duration(words) == 2

    def test_long_post(self):
        words = "word " * 450
        assert get_reading_duration(words) == 3

    def test_non_latin_chars(self):
        non_latin_text = "这是一些中文文本"
        assert get_reading_duration(non_latin_text) == 1

    def test_mixed_whitespace(self):
        body = "This\nhas\tmultiple  whitespace\rtypes"
        assert get_reading_duration(body) == 1

    def test_punctuation_only(self):
        assert get_reading_duration("... ,, !! ??") == 1

    def test_minimum_one_minute(self):
        assert get_reading_duration("tiny") == 1