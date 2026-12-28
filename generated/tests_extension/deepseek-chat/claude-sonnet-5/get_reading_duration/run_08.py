import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_excessive_whitespace(self):
        assert get_reading_duration("    ") == 1

    def test_single_word(self):
        assert get_reading_duration("word") == 1

    def test_exact_word_count(self):
        assert get_reading_duration("word " * 200) == 1

    def test_just_over_word_count(self):
        assert get_reading_duration("word " * 201) == 2

    def test_long_post(self):
        assert get_reading_duration("word " * 450) == 3

    def test_non_latin_characters(self):
        assert get_reading_duration("这是一个测试") == 1

    def test_mixed_characters(self):
        assert get_reading_duration("This is a 测试") == 1

    def test_multiple_spaces_between_words(self):
        assert get_reading_duration("word   word") == 1

    def test_newlines_and_tabs(self):
        assert get_reading_duration("word\nword\tword") == 1

    def test_large_number_of_words(self):
        assert get_reading_duration("word " * 1000) == 5