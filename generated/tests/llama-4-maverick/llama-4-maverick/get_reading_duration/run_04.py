# test_implementation.py
import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_excessive_whitespace(self):
        assert get_reading_duration("    ") == 1

    def test_short_text(self):
        assert get_reading_duration("This is a simple sentence.") == 1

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
        # Test with multiple words but less than 200
        assert get_reading_duration("word " * 100) == 1

    def test_input_type(self):
        # Test that the function raises an error for non-string input
        with pytest.raises(TypeError):
            get_reading_duration(123)

    def test_output_type(self):
        # Test that the function returns an integer
        assert isinstance(get_reading_duration("test"), int)

def test_get_reading_duration_minimum_return_value():
    assert get_reading_duration("") == 1
    assert get_reading_duration("a") == 1