import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only(self):
        assert get_reading_duration("    ") == 1

    def test_short_text(self):
        assert get_reading_duration("This is a short text.") == 1

    def test_exact_word_count_threshold(self):
        # 200 words should be exactly 1 minute
        text = "word " * 200
        assert get_reading_duration(text) == 1

    def test_above_word_count_threshold(self):
        # 201 words should be 2 minutes
        text = "word " * 201
        assert get_reading_duration(text) == 2

    def test_long_text(self):
        # 450 words should be 3 minutes (450/200=2.25, rounded up to 3)
        text = "word " * 450
        assert get_reading_duration(text) == 3

    def test_non_latin_characters(self):
        # Chinese text without whitespace - treated as one "word"
        assert get_reading_duration("这是一个测试") == 1

    def test_mixed_content(self):
        # Mixed content with whitespace and punctuation
        text = "This is a test.  Another sentence! With some, punctuation."
        assert get_reading_duration(text) == 1

    def test_minimum_duration(self):
        # Verify minimum duration is always returned
        assert get_reading_duration("a") == 1