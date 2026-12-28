# test_implementation.py
from implementation import get_reading_duration
import pytest

class TestGetReadingDuration:
    def test_normal_paragraph(self):
        body = "This is a simple blog post with about fifty words total."
        assert get_reading_duration(body) == 1

    def test_long_post(self):
        body = "word " * 450
        assert get_reading_duration(body) == 3

    def test_empty_body(self):
        assert get_reading_duration("") == 1

    def test_excessive_whitespace(self):
        assert get_reading_duration("    ") == 1

    def test_single_word(self):
        assert get_reading_duration("word") == 1

    def test_multiple_words(self):
        body = "word " * 200
        assert get_reading_duration(body) == 1

    def test_exactly_one_minute(self):
        body = "word " * 200
        assert get_reading_duration(body) == 1

    def test_just_over_one_minute(self):
        body = "word " * 201
        assert get_reading_duration(body) == 2

    def test_non_latin_characters(self):
        # Note: This test case acknowledges the known edge case
        # that non-latin characters may affect word counting accuracy.
        body = ""  # Example non-latin text
        assert get_reading_duration(body) == 1

    def test_large_input(self):
        body = "word " * 10000
        assert get_reading_duration(body) > 1

    @pytest.mark.parametrize("input_body, expected_duration", [
        ("", 1),
        ("word", 1),
        ("word " * 199, 1),
        ("word " * 200, 1),
        ("word " * 201, 2),
        ("word " * 400, 2),
        ("word " * 401, 3),
    ])
    def test_reading_duration(self, input_body, expected_duration):
        assert get_reading_duration(input_body) == expected_duration