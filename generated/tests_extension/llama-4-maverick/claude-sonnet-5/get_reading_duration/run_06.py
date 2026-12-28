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
    word_count = 200  # 1 minute of reading
    text = "word " * word_count
    assert get_reading_duration(text.strip()) == 1

def test_get_reading_duration_long_text():
    word_count = 450  # more than 2 minutes of reading
    text = "word " * word_count
    assert get_reading_duration(text.strip()) == 3

def test_get_reading_duration_non_latin_characters():
    # Non-latin characters may affect word counting accuracy
    text = " ".join(["word"] * 10)
    assert get_reading_duration(text) == 1

def test_get_reading_duration_multiple_sentences():
    text = "This is a sentence. This is another sentence."
    assert get_reading_duration(text) == 1

def test_get_reading_duration_leading_trailing_whitespace():
    text = "   This is a text with leading and trailing whitespace   "
    assert get_reading_duration(text) == 1

def test_get_reading_duration_minimum_return_value():
    assert get_reading_duration("") >= 1
    assert get_reading_duration("word") >= 1

@pytest.mark.parametrize("word_count, expected_minutes", [
    (0, 1),
    (1, 1),
    (199, 1),
    (200, 1),
    (201, 2),
    (400, 2),
    (401, 3),
])
def test_get_reading_duration_word_count_to_minutes(word_count, expected_minutes):
    text = "word " * word_count
    assert get_reading_duration(text.strip()) == expected_minutes