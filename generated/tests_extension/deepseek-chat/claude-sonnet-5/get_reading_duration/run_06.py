import pytest
from implementation import get_reading_duration


class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_only_whitespace(self):
        assert get_reading_duration("    ") == 1

    def test_single_word(self):
        assert get_reading_duration("word") == 1

    def test_exactly_200_words(self):
        assert get_reading_duration("word " * 199 + "word") == 1

    def test_201_words(self):
        assert get_reading_duration("word " * 200 + "word") == 2

    def test_450_words(self):
        assert get_reading_duration("word " * 450) == 3

    def test_mixed_whitespace(self):
        assert get_reading_duration("word \nword\tword") == 1

    def test_non_latin_chars(self):
        assert get_reading_duration("中文 测试") == 1

    def test_long_non_latin_text(self):
        assert get_reading_duration("测试 " * 500) == 3

    def test_punctuation_counts_as_words(self):
        assert get_reading_duration("Hello, world!") == 1

    def test_html_tags(self):
        assert get_reading_duration("<p>Hello world</p>") == 2