# test_get_reading_duration.py

import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    
    def test_normal_paragraph(self):
        # Test with a normal paragraph
        body = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(body) == 1

    def test_long_post(self):
        # Test with a long post
        body = "word " * 450
        assert get_reading_duration(body) == 3

    def test_empty_body(self):
        # Test with an empty body
        body = ""
        assert get_reading_duration(body) == 1

    def test_whitespace_only(self):
        # Test with whitespace only
        body = "    "
        assert get_reading_duration(body) == 1

    def test_single_word(self):
        # Test with a single word
        body = "word"
        assert get_reading_duration(body) == 1

    def test_two_words(self):
        # Test with two words
        body = "word word"
        assert get_reading_duration(body) == 1

    def test_exactly_200_words(self):
        # Test with exactly 200 words
        body = "word " * 200
        assert get_reading_duration(body) == 1

    def test_more_than_200_words(self):
        # Test with more than 200 words
        body = "word " * 201
        assert get_reading_duration(body) == 2

    def test_non_latin_characters(self):
        # Test with non-latin characters
        body = "这是一个测试"  # This is a test in Chinese
        assert get_reading_duration(body) == 1

    def test_mixed_content(self):
        # Test with mixed content
        body = "This is a test. 这是一个测试"
        assert get_reading_duration(body) == 1