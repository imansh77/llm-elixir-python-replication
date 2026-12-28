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

    def test_three_words(self):
        # Test with three words
        body = "word word word"
        assert get_reading_duration(body) == 1

    def test_four_words(self):
        # Test with four words
        body = "word word word word"
        assert get_reading_duration(body) == 1

    def test_five_words(self):
        # Test with five words
        body = "word word word word word"
        assert get_reading_duration(body) == 1

    def test_non_latin_characters(self):
        # Test with non-latin characters
        body = "这是一个测试"
        assert get_reading_duration(body) == 1

    def test_excessive_whitespace(self):
        # Test with excessive whitespace between words
        body = "word    word"
        assert get_reading_duration(body) == 1

    def test_exactly_200_words(self):
        # Test with exactly 200 words
        body = "word " * 200
        assert get_reading_duration(body) == 1

    def test_more_than_200_words(self):
        # Test with 201 words
        body = "word " * 201
        assert get_reading_duration(body) == 2

    def test_exactly_400_words(self):
        # Test with exactly 400 words
        body = "word " * 400
        assert get_reading_duration(body) == 2

    def test_more_than_400_words(self):
        # Test with 401 words
        body = "word " * 401
        assert get_reading_duration(body) == 3