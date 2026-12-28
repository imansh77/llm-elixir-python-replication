# test_implementation.py
import pytest
from implementation import get_reading_duration

def test_get_reading_duration_empty_string():
    assert get_reading_duration("") == 1

def test_get_reading_duration_excessive_whitespace():
    assert get_reading_duration("    ") == 1

def test_get_reading_duration_short_text():
    assert get_reading_duration("This is a short text") == 1

def test_get_reading_duration_normal_paragraph():
    text = "This is a simple blog post with about fifty words total and some more words to make it a bit longer."
    assert get_reading_duration(text) == 1

def test_get_reading_duration_long_text():
    text = "word " * 450
    assert get_reading_duration(text) == 3

def test_get_reading_duration_non_latin_characters():
    # Note: The accuracy may vary due to the simple whitespace splitting
    chinese_text = " " * 10  # Whitespace-separated "words"
    assert get_reading_duration(chinese_text) == 1

def test_get_reading_duration_word_count_zero():
    assert get_reading_duration("") == 1

def test_get_reading_duration_word_count_one():
    assert get_reading_duration("word") == 1

def test_get_reading_duration_word_count_just_below_threshold():
    text = "word " * (200 - 1)  # 199 words
    assert get_reading_duration(text) == 1

def test_get_reading_duration_word_count_at_threshold():
    text = "word " * 200  # 200 words
    assert get_reading_duration(text) == 1

def test_get_reading_duration_word_count_just_above_threshold():
    text = "word " * (200 + 1)  # 201 words
    assert get_reading_duration(text) == 2

def test_get_reading_duration_returns_integer():
    assert isinstance(get_reading_duration("test"), int)

def test_get_reading_duration_returns_positive_integer():
    assert get_reading_duration("test") > 0

class TestGetReadingDurationEdgeCases:
    @pytest.mark.parametrize("input_text", ["", "   ", "\t", "\n"])
    def test_edge_cases_empty_or_whitespace(self, input_text):
        assert get_reading_duration(input_text) == 1

    @pytest.mark.parametrize("word_count", [0, 1, 199, 200, 201])
    def test_edge_cases_word_count(self, word_count):
        text = "word " * word_count
        expected_minutes = max(1, -(-word_count // 200))  # Ceiling division
        assert get_reading_duration(text.strip()) == expected_minutes