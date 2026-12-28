# test_implementation.py
from implementation import get_reading_duration
import pytest

class TestGetReadingDuration:
    def test_normal_paragraph(self):
        body = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(body) == 1

    def test_long_post(self):
        body = "word " * 450
        assert get_reading_duration(body) == 3

    def test_empty_body(self):
        assert get_reading_duration("") == 1

    def test_excessive_whitespace(self):
        body = "    "
        assert get_reading_duration(body) == 1

    def test_single_word(self):
        body = "word"
        assert get_reading_duration(body) == 1

    def test_multiple_words(self):
        body = "word " * 200
        assert get_reading_duration(body) == 1

    def test_word_count_just_below_threshold(self):
        body = "word " * 199
        assert get_reading_duration(body) == 1

    def test_word_count_just_above_threshold(self):
        body = "word " * 201
        assert get_reading_duration(body) == 2

    def test_non_latin_characters(self):
        # Note: This test case is to acknowledge the known edge case
        # where non-latin characters may affect word counting accuracy.
        body = " (nǐ hǎo)"
        assert get_reading_duration(body) == 1

    @pytest.mark.parametrize("body", ["", "   ", "\t", "\n"])
    def test_edge_cases(self, body):
        assert get_reading_duration(body) == 1