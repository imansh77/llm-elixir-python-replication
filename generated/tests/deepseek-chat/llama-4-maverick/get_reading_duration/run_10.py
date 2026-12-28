import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only(self):
        assert get_reading_duration("     ") == 1

    def test_minimal_content(self):
        assert get_reading_duration("word") == 1

    def test_rounded_up(self):
        assert get_reading_duration("word " * 199) == 1
        assert get_reading_duration("word " * 200) == 1
        assert get_reading_duration("word " * 201) == 2
        assert get_reading_duration("word " * 400) == 2
        assert get_reading_duration("word " * 401) == 3

    def test_non_latin_chars(self):
        assert get_reading_duration("中文 测试") == 1
        assert get_reading_duration("日本語 の テスト") == 1

    def test_mixed_words_and_whitespace(self):
        assert get_reading_duration("  word   word   ") == 1
        assert get_reading_duration("word\nword\tword") == 1

    def test_long_content(self):
        assert get_reading_duration("word " * 1000) == 5