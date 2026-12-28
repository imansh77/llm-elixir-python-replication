import pytest
from implementation import get_reading_duration


class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only(self):
        assert get_reading_duration("    ") == 1

    def test_single_word(self):
        assert get_reading_duration("word") == 1

    def test_exactly_200_words(self):
        assert get_reading_duration("word " * 199 + "word") == 1

    def test_201_words(self):
        assert get_reading_duration("word " * 200 + "word") == 2

    def test_450_words(self):
        assert get_reading_duration("word " * 449 + "word") == 3

    def test_non_latin_chars(self):
        assert get_reading_duration("你好 世界") == 1

    def test_mixed_chars(self):
        assert get_reading_duration("hello 世界") == 1

    def test_punctuation(self):
        assert get_reading_duration("This, is a test. With punctuation!") == 1

    def test_newlines(self):
        assert get_reading_duration("word\nword\nword") == 1

    def test_tabs(self):
        assert get_reading_duration("word\tword\tword") == 1

    def test_long_text(self):
        assert get_reading_duration("word " * 1000) == 5