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

    def test_six_words(self):
        # Test with six words
        body = "word word word word word word"
        assert get_reading_duration(body) == 1

    def test_seven_words(self):
        # Test with seven words
        body = "word word word word word word word"
        assert get_reading_duration(body) == 1

    def test_eight_words(self):
        # Test with eight words
        body = "word word word word word word word word"
        assert get_reading_duration(body) == 1

    def test_nine_words(self):
        # Test with nine words
        body = "word word word word word word word word word"
        assert get_reading_duration(body) == 1

    def test_ten_words(self):
        # Test with ten words
        body = "word word word word word word word word word word"
        assert get_reading_duration(body) == 1

    def test_non_latin_characters(self):
        # Test with non-latin characters
        body = "这是一个测试"
        assert get_reading_duration(body) == 1