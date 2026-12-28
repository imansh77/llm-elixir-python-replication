import pytest
from implementation import get_reading_duration


class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only(self):
        assert get_reading_duration("    ") == 1

    def test_min_words(self):
        assert get_reading_duration("word") == 1

    def test_high_word_count(self):
        assert get_reading_duration("word " * 450) == 3

    def test_exact_boundary(self):
        assert get_reading_duration("word " * 200) == 1
        assert get_reading_duration("word " * 201) == 2

    def test_non_latin_chars(self):
        assert get_reading_duration("你好 你好 你好") == 1

    def test_mixed_content(self):
        body = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. " * 100
        assert get_reading_duration(body) == 2

    def test_with_line_breaks(self):
        body = "word\n" * 150
        assert get_reading_duration(body) == 1