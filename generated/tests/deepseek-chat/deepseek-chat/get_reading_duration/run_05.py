import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only(self):
        assert get_reading_duration("    ") == 1

    def test_min_words(self):
        assert get_reading_duration("word") == 1

    def test_short_post(self):
        assert get_reading_duration("short blog post") == 1

    def test_exact_200_words(self):
        assert get_reading_duration("word " * 199 + "word") == 1

    def test_201_words(self):
        assert get_reading_duration("word " * 200 + "word") == 2

    def test_long_post(self):
        assert get_reading_duration("word " * 450) == 3

    def test_non_latin_chars(self):
        assert get_reading_duration("你好 世界") == 1

    def test_mixed_chars(self):
        assert get_reading_duration("hello 你好 world") == 1

    def test_newlines_and_tabs(self):
        assert get_reading_duration("multi\nline\tstring") == 1

    def test_punctuation_attached(self):
        assert get_reading_duration("hello,world!how?are.you") == 1

    def test_punctuation_separate(self):
        assert get_reading_duration("hello , world ! how ? are . you") == 1

    def test_html_tags(self):
        assert get_reading_duration("<p>hello world</p>") == 1