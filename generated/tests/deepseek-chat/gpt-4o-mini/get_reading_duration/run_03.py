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

    def test_long_post(self):
        assert get_reading_duration("word " * 450) == 3

    def test_non_latin_characters(self):
        assert get_reading_duration("这是一个测试") == 1  # Chinese text without spaces
        assert get_reading_duration("これはテストです") == 1  # Japanese text without spaces
        assert get_reading_duration("테스트입니다") == 1  # Korean text without spaces

    def test_mixed_word_separators(self):
        assert get_reading_duration("word\nword\tword  word") == 1

    def test_punctuation_in_words(self):
        assert get_reading_duration("word, testing! right? probably.") == 1

    def test_minimum_duration(self):
        assert get_reading_duration("a") == 1
        assert get_reading_duration("a " * 199) == 1