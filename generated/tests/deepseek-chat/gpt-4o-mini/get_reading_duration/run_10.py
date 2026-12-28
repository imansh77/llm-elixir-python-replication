import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only(self):
        assert get_reading_duration("   \n\t ") == 1

    def test_minimal_content(self):
        assert get_reading_duration("word") == 1

    def test_single_word_boundary(self):
        assert get_reading_duration("word " * 199) == 1
        assert get_reading_duration("word " * 200) == 1
        assert get_reading_duration("word " * 201) == 2

    def test_multiple_words_edge_cases(self):
        assert get_reading_duration("word " * 450) == 3
        assert get_reading_duration("word " * 400) == 2
        assert get_reading_duration("word " * 401) == 3

    def test_multiline_content(self):
        text = "Lorem ipsum dolor sit amet,\nconsectetur adipiscing elit.\n" * 100
        assert get_reading_duration(text) == 3  # ~300 words

    def test_non_latin_characters(self):
        text = "汉字 " * 200  # Chinese characters
        assert get_reading_duration(text) == 1  # counts whitespace-separated tokens

    def test_mixed_content(self):
        text = "English 汉字 mixed " * 150
        assert get_reading_duration(text) == 2  # ~450 tokens

    def test_punctuation_handling(self):
        text = "word,word.word!word?word;word:word " * 50
        assert get_reading_duration(text) == 1  # 350 tokens (punctuation attached)