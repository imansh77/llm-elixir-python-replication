import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only(self):
        assert get_reading_duration("     ") == 1

    def test_single_word(self):
        assert get_reading_duration("word") == 1

    def test_minimum_words(self):
        assert get_reading_duration("word " * 200) == 1

    def test_boundary_condition(self):
        assert get_reading_duration("word " * 201) == 2

    def test_long_post(self):
        assert get_reading_duration("word " * 450) == 3

    def test_non_latin_chars(self):
        assert get_reading_duration("こんにちは 你好 안녕하세요") == 1

    def test_mixed_chars(self):
        assert get_reading_duration("hello こんにちは 你好 안녕하세요 world") == 1

    def test_newlines_tabs(self):
        assert get_reading_duration("word\nword\tword") == 1

    def test_small_post(self):
        assert get_reading_duration("This is a short blog post") == 1

    def test_very_long_post(self):
        assert get_reading_duration("word " * 2000) == 10