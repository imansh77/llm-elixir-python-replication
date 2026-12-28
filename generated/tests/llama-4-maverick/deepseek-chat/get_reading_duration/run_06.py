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

    def test_short_text(self):
        assert get_reading_duration("This is a simple sentence.") == 1

    def test_long_text(self):
        assert get_reading_duration("word " * 450) == 3

    def test_non_latin_characters(self):
        # Note: This test case acknowledges the known edge case
        # that non-latin characters may affect word counting accuracy.
        assert get_reading_duration("hello ") == 1
        assert get_reading_duration("") == 1

    def test_reading_speed_assumption(self):
        # Test that the function assumes a reading speed of 200 words per minute.
        assert get_reading_duration("word " * 200) == 1
        assert get_reading_duration("word " * 201) == 2

    @pytest.mark.parametrize("input_str, expected_duration", [
        ("", 1),
        ("word", 1),
        ("word " * 199, 1),
        ("word " * 200, 1),
        ("word " * 201, 2),
        ("word " * 400, 2),
        ("word " * 401, 3),
    ])
    def test_reading_duration_calculation(self, input_str, expected_duration):
        assert get_reading_duration(input_str) == expected_duration