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
        body = "这是一个测试"  # This means "This is a test" in Chinese
        assert get_reading_duration(body) == 1

    def test_short_body(self):
        # Test with a short body
        body = "word"
        assert get_reading_duration(body) == 1

    def test_exactly_200_words(self):
        # Test with exactly 200 words
        body = "word " * 200
        assert get_reading_duration(body) == 1

    def test_just_over_200_words(self):
        # Test with just over 200 words
        body = "word " * 201
        assert get_reading_duration(body) == 2

    def test_just_under_400_words(self):
        # Test with just under 400 words
        body = "word " * 399
        assert get_reading_duration(body) == 2

    def test_exactly_400_words(self):
        # Test with exactly 400 words
        body = "word " * 400
        assert get_reading_duration(body) == 2

    def test_just_over_400_words(self):
        # Test with just over 400 words
        body = "word " * 401
        assert get_reading_duration(body) == 3