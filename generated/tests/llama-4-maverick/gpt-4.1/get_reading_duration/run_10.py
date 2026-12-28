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

    def test_average_text(self):
        text = "word " * 200
        assert get_reading_duration(text) == 1

    def test_long_text(self):
        text = "word " * 450
        assert get_reading_duration(text) == 3

    def test_very_long_text(self):
        text = "word " * 1000
        assert get_reading_duration(text) == 5

    def test_non_latin_characters(self):
        # Note: This test case acknowledges the known edge case
        # that non-latin characters may affect word counting accuracy.
        chinese_text = " (nǐ hǎo)"
        assert get_reading_duration(chinese_text) == 1

    def test_input_type(self):
        with pytest.raises(TypeError):
            get_reading_duration(123)

    def test_output_type(self):
        assert isinstance(get_reading_duration("test"), int)

    def test_minimum_return_value(self):
        assert get_reading_duration("") >= 1
        assert get_reading_duration("a") >= 1

def test_get_reading_duration_edge_cases():
    # Test with a single word
    assert get_reading_duration("word") == 1
    # Test with multiple words but less than 200
    assert get_reading_duration("word " * 150) == 1
    # Test with exactly 200 words
    assert get_reading_duration("word " * 200) == 1
    # Test with 201 words
    assert get_reading_duration("word " * 201) == 2