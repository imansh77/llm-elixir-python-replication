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

    def test_non_latin_characters(self):
        # Test with non-latin characters
        body = "这是一个简单的博客文章。"
        assert get_reading_duration(body) == 1

    def test_single_word(self):
        # Test with a single word
        body = "Hello"
        assert get_reading_duration(body) == 1

    def test_multiple_words_below_threshold(self):
        # Test with multiple words that still round to 1 minute
        body = "This is a test"
        assert get_reading_duration(body) == 1

    def test_exactly_two_minutes(self):
        # Test with a body that should take exactly two minutes
        body = "word " * 400  # 400 words
        assert get_reading_duration(body) == 2

    def test_exactly_one_minute(self):
        # Test with a body that should take exactly one minute
        body = "word " * 200  # 200 words
        assert get_reading_duration(body) == 1