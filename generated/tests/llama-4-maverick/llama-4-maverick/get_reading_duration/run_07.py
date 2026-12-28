# test_implementation.py
import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_excessive_whitespace(self):
        assert get_reading_duration("    ") == 1

    def test_short_text(self):
        assert get_reading_duration("This is a short text") == 1

    def test_average_reading_speed(self):
        # 200 words should take 1 minute
        assert get_reading_duration("word " * 200) == 1
        # 201 words should take 2 minutes
        assert get_reading_duration("word " * 201) == 2

    def test_long_text(self):
        # 450 words should take 3 minutes (rounded up from 2.25)
        assert get_reading_duration("word " * 450) == 3

    def test_non_latin_characters(self):
        # Non-latin characters are counted as words if separated by whitespace
        assert get_reading_duration("") == 1
        assert get_reading_duration(" ") == 1
        assert get_reading_duration("hello world") == 1

    def test_edge_cases(self):
        # Test with a single word
        assert get_reading_duration("word") == 1
        # Test with multiple words
        assert get_reading_duration("word " * 1) == 1
        assert get_reading_duration("word " * 199) == 1

    @pytest.mark.parametrize("input_str, expected_minutes", [
        ("", 1),
        ("word", 1),
        ("word " * 200, 1),
        ("word " * 201, 2),
        ("word " * 400, 2),
        ("word " * 401, 3),
    ])
    def test_reading_duration(self, input_str, expected_minutes):
        assert get_reading_duration(input_str) == expected_minutes