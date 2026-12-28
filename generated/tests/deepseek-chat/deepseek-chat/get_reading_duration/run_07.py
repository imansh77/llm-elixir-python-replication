import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only(self):
        assert get_reading_duration("  \t\n  ") == 1

    def test_single_word(self):
        assert get_reading_duration("Hello") == 1

    def test_exact_word_threshold(self):
        assert get_reading_duration("word " * 200) == 1
        assert get_reading_duration("word " * 201) == 2

    def test_long_text(self):
        assert get_reading_duration("word " * 450) == 3

    def test_non_latin_text(self):
        assert get_reading_duration("こんにちは 世界") == 1  # 2 words

    def test_punctuation_counts_as_word(self):
        assert get_reading_duration("Hello, world!") == 1  # 3 words including punctuation

    def test_newlines_and_tabs(self):
        text = "First line\nSecond line\tThird line"
        assert get_reading_duration(text) == 1  # 6 words

    def test_minimum_output(self):
        assert get_reading_duration("a") == 1
        assert get_reading_duration("a " * 100) == 1

    def test_rounding_up_behavior(self):
        assert get_reading_duration("word " * 199) == 1
        assert get_reading_duration("word " * 200) == 1
        assert get_reading_duration("word " * 201) == 2
        assert get_reading_duration("word " * 400) == 2
        assert get_reading_duration("word " * 401) == 3