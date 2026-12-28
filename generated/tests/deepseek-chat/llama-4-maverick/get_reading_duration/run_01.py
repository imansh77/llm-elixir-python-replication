import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only(self):
        assert get_reading_duration("     \n\t") == 1

    def test_single_word(self):
        assert get_reading_duration("word") == 1

    def test_199_words(self):
        content = "word " * 199
        assert get_reading_duration(content) == 1

    def test_200_words(self):
        content = "word " * 200
        assert get_reading_duration(content) == 1

    def test_201_words(self):
        content = "word " * 201
        assert get_reading_duration(content) == 2

    def test_450_words(self):
        content = "word " * 450
        assert get_reading_duration(content) == 3

    def test_mixed_whitespace(self):
        content = "word\nword\tword\rword word"
        assert get_reading_duration(content) == 1

    def test_non_latin_chars(self):
        content = "中文 测试 文字"
        assert get_reading_duration(content) == 1

    def test_long_content(self):
        content = "word " * 1000
        assert get_reading_duration(content) == 5

    def test_huge_content(self):
        content = "word " * 99999
        assert get_reading_duration(content) == 500