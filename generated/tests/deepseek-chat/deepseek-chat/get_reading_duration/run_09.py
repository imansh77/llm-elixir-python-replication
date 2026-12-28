import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only(self):
        assert get_reading_duration("    ") == 1

    def test_single_word(self):
        assert get_reading_duration("word") == 1

    def test_200_words(self):
        assert get_reading_duration("word " * 200) == 1

    def test_201_words(self):
        assert get_reading_duration("word " * 201) == 2

    def test_399_words(self):
        assert get_reading_duration("word " * 399) == 2

    def test_400_words(self):
        assert get_reading_duration("word " * 400) == 2

    def test_401_words(self):
        assert get_reading_duration("word " * 401) == 3

    def test_non_latin_chars(self):
        assert get_reading_duration("这是一个测试") == 1

    def test_mixed_chars(self):
        assert get_reading_duration("This 是一个 test with 混合 characters") == 1

    def test_excessive_whitespace(self):
        assert get_reading_duration("word   \n  \t word") == 1

    def test_example1_normal_paragraph(self):
        sample = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(sample) == 1

    def test_example2_long_post(self):
        assert get_reading_duration("word " * 450) == 3

    def test_example3_empty_body(self):
        assert get_reading_duration("") == 1