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
        assert get_reading_duration("This is a simple blog post") == 1

    def test_long_text(self):
        assert get_reading_duration("word " * 450) == 3

    def test_non_latin_characters(self):
        # Note: The implementation may not accurately count non-latin words
        assert get_reading_duration("hello ") == 1
        assert get_reading_duration("") == 1

    def test_word_count_divisible_by_200(self):
        assert get_reading_duration("word " * 200) == 1

    def test_word_count_not_divisible_by_200(self):
        assert get_reading_duration("word " * 201) == 2

    @pytest.mark.parametrize("word_count", [0, 1, 199, 200, 201])
    def test_various_word_counts(self, word_count):
        body = "word " * word_count
        expected_minutes = max(1, -(-word_count // 200))  # equivalent to math.ceil(word_count / 200)
        assert get_reading_duration(body.strip()) == expected_minutes