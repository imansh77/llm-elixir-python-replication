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

    def test_non_latin_characters(self):
        assert get_reading_duration("中文 测试") == 1

    def test_mixed_whitespace(self):
        assert get_reading_duration("word \tword\nword") == 1

    def test_long_text_with_punctuation(self):
        text = "This is a longer text. It contains multiple sentences, " * 50
        assert get_reading_duration(text) == 1

    def test_minimum_round_up(self):
        assert get_reading_duration("word " * 199) == 1
        assert get_reading_duration("word " * 200) == 1
        assert get_reading_duration("word " * 201) == 2