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
        # 201 words should take 2 minutes
        assert get_reading_duration("word " * 201) == 2

    def test_long_post(self):
        # 450 words should take 3 minutes (rounded up from 2.25)
        assert get_reading_duration("word " * 450) == 3

    def test_non_latin_characters(self):
        # Non-latin characters are counted as words if separated by whitespace
        assert get_reading_duration("") == 1
        assert get_reading_duration("hello ") == 1
        assert get_reading_duration("hello world") == 1

    def test_multiple_paragraphs(self):
        # Multiple paragraphs should be counted together
        post = "This is a paragraph.\n\nThis is another paragraph."
        assert get_reading_duration(post) == 1

    def test_punctuation(self):
        # Punctuation attached to words should not affect the count
        assert get_reading_duration("Hello, world!") == 1

    def test_input_type(self):
        # Test that the function raises a TypeError for non-string inputs
        with pytest.raises(TypeError):
            get_reading_duration(123)

    def test_return_type(self):
        # Test that the function returns an integer
        assert isinstance(get_reading_duration("test"), int)

def test_get_reading_duration_minimum_return_value():
    assert get_reading_duration("") >= 1