import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only(self):
        assert get_reading_duration("    ") == 1

    def test_single_word(self):
        assert get_reading_duration("word") == 1

    def test_minimum_words(self):
        assert get_reading_duration("word " * 199) == 1

    def test_boundary_words(self):
        assert get_reading_duration("word " * 200) == 1
        assert get_reading_duration("word " * 201) == 2

    def test_long_text(self):
        assert get_reading_duration("word " * 450) == 3

    def test_non_latin_chars(self):
        assert get_reading_duration("中文 测试") == 1

    def test_mixed_chars(self):
        assert get_reading_duration("Hello 世界") == 1

    def test_punctuation_included(self):
        assert get_reading_duration("Hello, world! How are you?") == 1