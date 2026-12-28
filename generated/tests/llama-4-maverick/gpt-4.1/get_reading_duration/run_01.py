# test_implementation.py
import pytest
from implementation import get_reading_duration

def test_get_reading_duration_empty_string():
    assert get_reading_duration("") == 1

def test_get_reading_duration_excessive_whitespace():
    assert get_reading_duration("    ") == 1

def test_get_reading_duration_single_word():
    assert get_reading_duration("word") == 1

def test_get_reading_duration_short_text():
    assert get_reading_duration("This is a short text") == 1

def test_get_reading_duration_average_reading_speed():
    # 200 words should take 1 minute
    assert get_reading_duration("word " * 200) == 1
    # 201 words should take 2 minutes
    assert get_reading_duration("word " * 201) == 2

def test_get_reading_duration_long_text():
    # 400 words should take 2 minutes
    assert get_reading_duration("word " * 400) == 2
    # 401 words should take 3 minutes
    assert get_reading_duration("word " * 401) == 3

def test_get_reading_duration_non_latin_characters():
    # Non-latin characters are counted as words if separated by whitespace
    assert get_reading_duration("") == 1
    assert get_reading_duration(" ") == 1
    assert get_reading_duration("hello ") == 1
    assert get_reading_duration("hello world") == 1

def test_get_reading_duration_returns_integer():
    assert isinstance(get_reading_duration("test"), int)

def test_get_reading_duration_minimum_return_value():
    assert get_reading_duration("") >= 1
    assert get_reading_duration("a") >= 1

class TestGetReadingDurationEdgeCases:
    @pytest.mark.parametrize("input_str", ["", "   ", "\t", "\n"])
    def test_edge_cases_empty_or_whitespace(self, input_str):
        assert get_reading_duration(input_str) == 1

    @pytest.mark.parametrize("word_count", [0, 1, 199, 200, 201])
    def test_edge_cases_word_count(self, word_count):
        input_str = "word " * word_count
        input_str = input_str.strip()  # Remove trailing whitespace
        expected_minutes = max(1, (word_count + 199) // 200)
        assert get_reading_duration(input_str) == expected_minutes