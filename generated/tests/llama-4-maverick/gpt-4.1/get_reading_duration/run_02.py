# test_implementation.py
import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_excessive_whitespace(self):
        assert get_reading_duration("    ") == 1

    def test_single_word(self):
        assert get_reading_duration("word") == 1

    def test_average_reading_speed(self):
        # 200 words should take 1 minute
        assert get_reading_duration("word " * 200) == 1
        # 201 words should take 2 minutes (due to rounding up)
        assert get_reading_duration("word " * 201) == 2

    def test_long_post(self):
        # 400 words should take 2 minutes
        assert get_reading_duration("word " * 400) == 2
        # 401 words should take 3 minutes (due to rounding up)
        assert get_reading_duration("word " * 401) == 3

    def test_non_latin_characters(self):
        # Non-latin characters are counted as words if separated by whitespace
        assert get_reading_duration("") == 1
        assert get_reading_duration(" ") == 1
        assert get_reading_duration("hello world") == 1

    def test_multiple_sentences(self):
        text = "This is a simple sentence. This is another sentence."
        assert get_reading_duration(text) == 1

    def test_punctuation_attached_to_words(self):
        text = "word, word. word!"
        assert get_reading_duration(text) == 1

    def test_input_with_trailing_whitespace(self):
        assert get_reading_duration("word " * 200 + "   ") == 1

    def test_input_with_leading_whitespace(self):
        assert get_reading_duration("   " + "word " * 200) == 1

def test_get_reading_duration_returns_integer():
    assert isinstance(get_reading_duration("test"), int)

def test_get_reading_duration_minimum_return_value():
    assert get_reading_duration("") >= 1