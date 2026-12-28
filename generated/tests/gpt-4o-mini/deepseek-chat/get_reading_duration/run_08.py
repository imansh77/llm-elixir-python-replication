import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    
    def test_normal_paragraph(self):
        # Test with a normal paragraph
        result = get_reading_duration("This is a simple blog post with about fifty words total ...")
        assert result == 1

    def test_long_post(self):
        # Test with a long post
        result = get_reading_duration("word " * 450)
        assert result == 3

    def test_empty_body(self):
        # Test with an empty body
        result = get_reading_duration("")
        assert result == 1

    def test_whitespace_only(self):
        # Test with whitespace only
        result = get_reading_duration("    ")
        assert result == 1

    def test_non_latin_characters(self):
        # Test with non-latin characters
        result = get_reading_duration("这是一个测试。")
        assert result == 1

    def test_exactly_one_minute(self):
        # Test with exactly 200 words
        result = get_reading_duration("word " * 200)
        assert result == 1

    def test_more_than_one_minute(self):
        # Test with 201 words
        result = get_reading_duration("word " * 201)
        assert result == 2

    def test_large_input(self):
        # Test with a very large input
        result = get_reading_duration("word " * 10000)
        assert result == 50