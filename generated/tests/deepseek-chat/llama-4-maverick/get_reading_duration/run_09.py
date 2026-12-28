import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only(self):
        assert get_reading_duration("   \t\n  ") == 1

    def test_single_word(self):
        assert get_reading_duration("word") == 1

    def test_200_words(self):
        text = "word " * 200
        assert get_reading_duration(text) == 1

    def test_201_words(self):
        text = "word " * 201
        assert get_reading_duration(text) == 2

    def test_400_words(self):
        text = "word " * 400
        assert get_reading_duration(text) == 2

    def test_450_words(self):
        text = "word " * 450
        assert get_reading_duration(text) == 3

    def test_non_latin_characters(self):
        text = "汉字 " * 100  # 100 Chinese characters
        assert get_reading_duration(text) == 1

    def test_mixed_content(self):
        text = "This is a blog post with 数字 and символы mixed in. " * 40
        assert get_reading_duration(text) == 1

    def test_long_whitespace_separated_words(self):
        text = "a" * 500 + " " + "b" * 500
        assert get_reading_duration(text) == 1

    def test_minimum_boundary(self):
        text = "word " * 199
        assert get_reading_duration(text) == 1

    def test_boundary_condition(self):
        text = "word " * 200
        assert get_reading_duration(text) == 1
        text = "word " * 201
        assert get_reading_duration(text) == 2

    def test_multiple_spaces_between_words(self):
        text = "word    word"  # multiple spaces
        assert get_reading_duration(text) == 1