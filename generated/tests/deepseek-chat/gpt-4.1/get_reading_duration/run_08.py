import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only(self):
        assert get_reading_duration("    ") == 1

    def test_short_text(self):
        assert get_reading_duration("This is a short sentence.") == 1

    def test_exactly_200_words(self):
        assert get_reading_duration("word " * 200) == 1

    def test_201_words(self):
        assert get_reading_duration("word " * 201) == 2

    def test_long_text(self):
        assert get_reading_duration("word " * 450) == 3

    def test_minimum_one_minute(self):
        assert get_reading_duration("a") == 1

    def test_punctuation_counts_as_word(self):
        assert get_reading_duration("Hello, world!") == 1

    def test_multiple_spaces_between_words(self):
        assert get_reading_duration("Hello    world") == 1

    def test_mixed_language_text(self):
        assert get_reading_duration("你好 world こんにちは") == 1