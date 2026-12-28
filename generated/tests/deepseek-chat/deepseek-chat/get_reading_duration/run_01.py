import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only(self):
        assert get_reading_duration("    \t\n") == 1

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

    def test_mixed_whitespace(self):
        body = "word \tword\n word \r  word"
        assert get_reading_duration(body) == 1

    def test_non_latin_characters(self):
        body = "これは テスト です"  # Japanese: "This is a test"
        assert get_reading_duration(body) == 1

    def test_long_text_with_punctuation(self):
        body = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. " * 100
        assert get_reading_duration(body) == 1

    def test_minimum_duration_guaranteed(self):
        body = "a"
        assert get_reading_duration(body) == 1