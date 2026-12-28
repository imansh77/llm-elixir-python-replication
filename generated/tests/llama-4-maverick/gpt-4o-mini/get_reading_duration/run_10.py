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
    # 200 words should take 1 minute to read
    assert get_reading_duration("word " * 200) == 1

def test_get_reading_duration_long_text():
    # 450 words should take 3 minutes to read (ceiling division)
    assert get_reading_duration("word " * 450) == 3

def test_get_reading_duration_non_latin_characters():
    # Non-latin characters are counted as words if separated by whitespace
    assert get_reading_duration("hello ") == 1
    assert get_reading_duration("hello world") == 1

def test_get_reading_duration_multiple_sentences():
    text = "This is a sentence. This is another sentence."
    assert get_reading_duration(text) == 1

def test_get_reading_duration_punctuation_attached_to_words():
    text = "This,is,a,sentence.With,punctuation."
    assert get_reading_duration(text) == 1

def test_get_reading_duration_leading_trailing_whitespace():
    text = "   This is a sentence.   "
    assert get_reading_duration(text) == 1

class TestEdgeCases:
    @pytest.mark.parametrize("input_str", ["", "   ", "\t", "\n"])
    def test_edge_cases(self, input_str):
        assert get_reading_duration(input_str) == 1

class TestReadingDurationCalculation:
    @pytest.mark.parametrize("words, expected_duration", [
        (0, 1),
        (1, 1),
        (199, 1),
        (200, 1),
        (201, 2),
        (400, 2),
        (401, 3),
    ])
    def test_reading_duration(self, words, expected_duration):
        text = "word " * words
        text = text.strip()  # Remove trailing whitespace
        assert get_reading_duration(text) == expected_duration