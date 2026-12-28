# test_implementation.py
import pytest
from implementation import get_reading_duration
import math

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

    def test_rounding_up(self):
        # Test that the result is rounded up
        assert get_reading_duration("word " * 199) == 1
        assert get_reading_duration("word " * 201) == 2

    def test_minimum_reading_time(self):
        # Ensure that the minimum reading time is 1 minute
        assert get_reading_duration("") == 1
        assert get_reading_duration("word") == 1

    @pytest.mark.parametrize("input_string, expected_output", [
        ("", 1),
        ("word", 1),
        ("word " * 200, 1),
        ("word " * 201, 2),
        ("word " * 450, 3),
    ])
    def test_parameterized(self, input_string, expected_output):
        assert get_reading_duration(input_string) == expected_output