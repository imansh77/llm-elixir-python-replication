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

    def test_long_post(self):
        assert get_reading_duration("word " * 450) == 3

    def test_non_latin_characters(self):
        assert get_reading_duration("これはテストです") == 1

    def test_mixed_chars_and_spaces(self):
        assert get_reading_duration("hello   世界   world") == 1

    def test_minimum_output(self):
        assert get_reading_duration("a") >= 1

    def test_word_count_rounding(self):
        assert get_reading_duration("word " * 399) == 2
        assert get_reading_duration("word " * 400) == 2
        assert get_reading_duration("word " * 401) == 3