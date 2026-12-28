import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only(self):
        assert get_reading_duration("    ") == 1

    def test_single_word(self):
        assert get_reading_duration("word") == 1

    def test_exactly_200_words(self):
        assert get_reading_duration("word " * 199 + "word") == 1

    def test_201_words(self):
        assert get_reading_duration("word " * 200 + "word") == 2

    def test_400_words(self):
        assert get_reading_duration("word " * 399 + "word") == 2

    def test_401_words(self):
        assert get_reading_duration("word " * 400 + "word") == 3

    def test_large_word_count(self):
        assert get_reading_duration("word " * 999 + "word") == 5

    def test_non_latin_characters(self):
        assert get_reading_duration("你好 世界") == 1

    def test_mixed_whitespace(self):
        assert get_reading_duration("word   \n  word\tword") == 1

    def test_punctuation_included(self):
        assert get_reading_duration("This is a sentence. With punctuation!") == 1

    def test_html_tags_in_body(self):
        assert get_reading_duration("<p>This is html</p>") == 1

    def test_long_string_no_spaces(self):
        assert get_reading_duration("a" * 1000) == 1

    def test_minimum_positive_case(self):
        assert get_reading_duration("a") == 1

    def test_exactly_400_words(self):
        assert get_reading_duration("word " * 399 + "word") == 2