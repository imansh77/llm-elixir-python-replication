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
        # Note: This test case is to acknowledge the known edge case
        # The function may not accurately count non-latin characters
        assert get_reading_duration("hello ") == 1

    def test_multiple_sentences(self):
        text = "This is a simple blog post. It has multiple sentences."
        assert get_reading_duration(text) == 1

    def test_reading_speed_assumption(self):
        # Test that the function assumes a reading speed of 200 wpm
        text = "word " * 200
        assert get_reading_duration(text) == 1
        text = "word " * 201
        assert get_reading_duration(text) == 2

    @pytest.mark.parametrize("input_text, expected_duration", [
        ("", 1),
        ("word", 1),
        ("word " * 199, 1),
        ("word " * 200, 1),
        ("word " * 201, 2),
        ("word " * 400, 2),
        ("word " * 401, 3),
    ])
    def test_reading_duration(self, input_text, expected_duration):
        assert get_reading_duration(input_text) == expected_duration