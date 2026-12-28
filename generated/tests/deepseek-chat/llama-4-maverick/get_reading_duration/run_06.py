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
        body = "word " * 200
        assert get_reading_duration(body) == 1

    def test_201_words(self):
        body = "word " * 201
        assert get_reading_duration(body) == 2

    def test_450_words(self):
        body = "word " * 450
        assert get_reading_duration(body) == 3

    def test_non_latin_characters(self):
        body = "这是一个测试 " * 400  # 400 Chinese words
        assert get_reading_duration(body) == 2

    def test_mixed_languages(self):
        body = "This is a test 这是一个测试 " * 100  # 400 words
        assert get_reading_duration(body) == 2

    def test_newlines_and_tabs(self):
        body = "word\nword\tword" + " word" * 197
        assert get_reading_duration(body) == 1

    def test_multiple_spaces_between_words(self):
        body = "word    word    word" + " word" * 197
        assert get_reading_duration(body) == 1