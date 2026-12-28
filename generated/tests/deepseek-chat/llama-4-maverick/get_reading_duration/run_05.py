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
        assert get_reading_duration("word " * 200) == 1

    def test_201_words(self):
        assert get_reading_duration("word " * 201) == 2

    def test_450_words(self):
        assert get_reading_duration("word " * 450) == 3

    def test_non_latin_characters(self):
        assert get_reading_duration("你好 こんにちは 안녕하세요") == 1

    def test_mixed_whitespace(self):
        assert get_reading_duration("word\nword\tword  word") == 1

    def test_long_string_no_whitespace(self):
        assert get_reading_duration("a" * 1000) == 1

    def test_exactly_400_words(self):
        assert get_reading_duration("word " * 400) == 2

    def test_minimum_rounded_up(self):
        assert get_reading_duration("word " * 1) == 1