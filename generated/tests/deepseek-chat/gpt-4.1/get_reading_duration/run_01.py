import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only(self):
        assert get_reading_duration("     ") == 1

    def test_single_word(self):
        assert get_reading_duration("word") == 1

    def test_exactly_200_words(self):
        body = "word " * 199 + "word"
        assert get_reading_duration(body) == 1

    def test_201_words(self):
        body = "word " * 200 + "word"
        assert get_reading_duration(body) == 2

    def test_450_words(self):
        body = "word " * 450
        assert get_reading_duration(body) == 3

    def test_non_latin_characters(self):
        body = "这是一个中文博客"
        assert get_reading_duration(body) == 1

    def test_mixed_input_with_newlines(self):
        body = """This is a paragraph.
        
        It has multiple lines and   extra spaces."""
        assert get_reading_duration(body) == 1

    def test_rounded_up_calculation(self):
        body = "word " * 199
        assert get_reading_duration(body) == 1
        body = "word " * 200
        assert get_reading_duration(body) == 1
        body = "word " * 201
        assert get_reading_duration(body) == 2

    def test_minimum_one_minute(self):
        assert get_reading_duration("short") == 1