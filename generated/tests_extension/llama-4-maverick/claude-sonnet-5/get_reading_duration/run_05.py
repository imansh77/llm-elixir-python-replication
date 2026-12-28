# test_implementation.py
from implementation import get_reading_duration
import pytest

class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_excessive_whitespace(self):
        assert get_reading_duration("    ") == 1

    def test_single_word(self):
        assert get_reading_duration("word") == 1

    def test_short_text(self):
        assert get_reading_duration("This is a short text") == 1

    def test_average_reading_speed(self):
        # 200 words should take 1 minute to read
        assert get_reading_duration("word " * 200) == 1
        # 201 words should take 2 minutes to read (rounded up)
        assert get_reading_duration("word " * 201) == 2

    def test_long_text(self):
        # 450 words should take 3 minutes to read (rounded up)
        assert get_reading_duration("word " * 450) == 3

    def test_non_latin_characters(self):
        # Non-latin characters are counted as words if separated by whitespace
        assert get_reading_duration("") == 1
        assert get_reading_duration("hello ") == 1

    def test_multiple_sentences(self):
        text = "This is a sentence. This is another sentence. And another one."
        assert get_reading_duration(text) == 1

    @pytest.mark.parametrize("input_text, expected_minutes", [
        ("", 1),
        ("word", 1),
        ("word " * 200, 1),
        ("word " * 201, 2),
        ("word " * 450, 3),
    ])
    def test_reading_duration(self, input_text, expected_minutes):
        assert get_reading_duration(input_text) == expected_minutes