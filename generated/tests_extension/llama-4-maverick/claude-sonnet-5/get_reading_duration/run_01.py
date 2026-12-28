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
        long_text = "word " * 450
        assert get_reading_duration(long_text) == 3

    def test_non_latin_characters(self):
        # Note: This test case acknowledges the known edge case
        # that non-latin characters may affect word counting accuracy.
        chinese_text = ""
        assert get_reading_duration(chinese_text) == 1

    def test_multiple_sentences(self):
        text = "This is a simple blog post. It has multiple sentences."
        assert get_reading_duration(text) == 1

    def test_punctuation(self):
        text = "This, is a simple blog post! With punctuation?"
        assert get_reading_duration(text) == 1

    def test_word_count_accuracy(self):
        text = "word " * 200
        assert get_reading_duration(text) == 1
        text = "word " * 201
        assert get_reading_duration(text) == 2

    def test_input_type(self):
        with pytest.raises(TypeError):
            get_reading_duration(123)

    def test_return_type(self):
        assert isinstance(get_reading_duration("test"), int)

def test_get_reading_duration_minimum_return_value():
    assert get_reading_duration("") >= 1