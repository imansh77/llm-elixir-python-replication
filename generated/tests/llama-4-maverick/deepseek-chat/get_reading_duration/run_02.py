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

    def test_long_text(self):
        # 400 words should take 2 minutes
        assert get_reading_duration("word " * 400) == 2
        # 401 words should take 3 minutes
        assert get_reading_duration("word " * 401) == 3

    def test_non_latin_characters(self):
        # Non-latin characters are counted as words if separated by whitespace
        assert get_reading_duration("") == 1
        assert get_reading_duration(" ") == 1
        assert get_reading_duration("hello world") == 1

    def test_punctuation(self):
        # Punctuation attached to words is counted as part of the word
        assert get_reading_duration("hello, world!") == 1

    @pytest.mark.parametrize("input_str, expected_minutes", [
        ("This is a simple blog post with about fifty words total", 1),
        ("word " * 450, 3),
        ("", 1),
    ])
    def test_example_calls(self, input_str, expected_minutes):
        assert get_reading_duration(input_str) == expected_minutes