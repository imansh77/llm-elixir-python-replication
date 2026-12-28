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
        assert get_reading_duration("word " * 199 + "word") == 1

    def test_201_words(self):
        assert get_reading_duration("word " * 200 + "word") == 2

    def test_450_words(self):
        assert get_reading_duration("word " * 450) == 3

    def test_multiple_spaces_between_words(self):
        assert get_reading_duration("word    word") == 1

    def test_non_latin_characters(self):
        assert get_reading_duration("你好 世界") == 1

    def test_mixed_content(self):
        assert get_reading_duration("This is a test. これはテストです。") == 1

    def test_long_content_with_punctuation(self):
        text = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. " * 100
        assert get_reading_duration(text) == 3