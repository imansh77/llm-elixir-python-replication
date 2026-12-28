import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_only_whitespace(self):
        assert get_reading_duration("     ") == 1

    def test_short_text(self):
        assert get_reading_duration("This is a short text.") == 1

    def test_exact_word_count(self):
        assert get_reading_duration("word " * 199 + "word") == 1
        assert get_reading_duration("word " * 200 + "word") == 2

    def test_long_text(self):
        assert get_reading_duration("word " * 450) == 3

    def test_minimum_one_minute(self):
        # Even for very short text, must return at least 1
        assert get_reading_duration("a") == 1

    def test_non_latin_characters(self):
        # Although accuracy may vary due to whitespace splitting, it should still work
        assert get_reading_duration("汉字 汉字 汉字") == 1

    def test_punctuation_and_numbers(self):
        assert get_reading_duration("Hello, world! 12345") == 1

    def test_large_word_count(self):
        assert get_reading_duration("word " * 1000) == 5