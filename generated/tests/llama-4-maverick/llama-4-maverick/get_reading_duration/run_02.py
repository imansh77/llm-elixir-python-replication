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
        # 201 words should take 2 minutes (rounded up)
        assert get_reading_duration("word " * 201) == 2

    def test_long_post(self):
        # 450 words should take 3 minutes (rounded up)
        assert get_reading_duration("word " * 450) == 3

    def test_non_latin_characters(self):
        # Non-latin characters are counted as words if separated by whitespace
        assert get_reading_duration("") == 1
        assert get_reading_duration(" ") == 1
        assert get_reading_duration("hello world") == 1

    def test_punctuation(self):
        # Punctuation attached to words is counted as part of the word
        assert get_reading_duration("hello, world!") == 1

    def test_multiple_sentences(self):
        # Multiple sentences are counted correctly
        assert get_reading_duration("This is a sentence. This is another sentence.") == 1

    @pytest.mark.parametrize("word_count, expected_minutes", [
        (0, 1),
        (1, 1),
        (199, 1),
        (200, 1),
        (201, 2),
        (400, 2),
        (401, 3),
    ])
    def test_various_word_counts(self, word_count, expected_minutes):
        body = "word " * word_count
        assert get_reading_duration(body.strip()) == expected_minutes

def test_get_reading_duration_returns_integer():
    assert isinstance(get_reading_duration("test"), int)

def test_get_reading_duration_minimum_return_value():
    assert get_reading_duration("") >= 1