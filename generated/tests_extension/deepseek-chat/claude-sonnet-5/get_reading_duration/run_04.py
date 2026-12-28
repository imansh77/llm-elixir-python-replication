import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_excessive_whitespace(self):
        assert get_reading_duration("    ") == 1

    def test_single_word(self):
        assert get_reading_duration("word") == 1

    def test_short_post(self):
        assert get_reading_duration("This is a short post.") == 1

    def test_long_post(self):
        body = "word " * 450
        assert get_reading_duration(body) == 3

    def test_exact_word_count(self):
        body = "word " * 200
        assert get_reading_duration(body) == 1

    def test_one_word_over(self):
        body = "word " * 201
        assert get_reading_duration(body) == 2

    def test_non_latin_characters(self):
        body = "这是一个测试"
        assert get_reading_duration(body) == 1

    def test_mixed_characters(self):
        body = "This is a test 这是一个测试"
        assert get_reading_duration(body) == 1

    def test_multiple_spaces(self):
        body = "word   word    word"
        assert get_reading_duration(body) == 1

    def test_newlines(self):
        body = "word\nword\nword"
        assert get_reading_duration(body) == 1

    def test_tabs(self):
        body = "word\tword\tword"
        assert get_reading_duration(body) == 1

    def test_mixed_whitespace(self):
        body = "word \t\nword \t\nword"
        assert get_reading_duration(body) == 1