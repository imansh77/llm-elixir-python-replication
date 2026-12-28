import pytest
from implementation import get_reading_duration


class TestGetReadingDuration:
    """Tests for the get_reading_duration function."""

    # --- Happy path tests ---

    def test_normal_paragraph_returns_one_minute(self):
        body = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(body) == 1

    def test_long_post_450_words_returns_three_minutes(self):
        body = "word " * 450
        assert get_reading_duration(body) == 3

    def test_exact_200_words_returns_one_minute(self):
        body = "word " * 200
        assert get_reading_duration(body) == 1

    def test_201_words_returns_two_minutes(self):
        body = "word " * 201
        assert get_reading_duration(body) == 2

    def test_400_words_returns_two_minutes(self):
        body = "word " * 400
        assert get_reading_duration(body) == 2

    def test_401_words_returns_three_minutes(self):
        body = "word " * 401
        assert get_reading_duration(body) == 3

    def test_1000_words_returns_five_minutes(self):
        body = "word " * 1000
        assert get_reading_duration(body) == 5

    # --- Edge cases ---

    def test_empty_string_returns_one(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_returns_one(self):
        assert get_reading_duration("    ") == 1

    def test_tabs_and_newlines_only_returns_one(self):
        assert get_reading_duration("\t\n   \n\t") == 1

    def test_single_word_returns_one(self):
        assert get_reading_duration("hello") == 1

    def test_single_character_returns_one(self):
        assert get_reading_duration("a") == 1

    def test_few_words_returns_one(self):
        assert get_reading_duration("one two three four five") == 1

    def test_non_latin_chinese_text(self):
        # Whitespace splitting treats a contiguous Chinese string as one "word"
        body = "这是一个测试博客文章内容"
        assert get_reading_duration(body) == 1

    def test_non_latin_chinese_text_with_spaces(self):
        body = "这 是 一 个 测 试" * 50  # many space separated tokens
        result = get_reading_duration(body)
        assert result >= 1

    def test_mixed_whitespace_types(self):
        body = "word1\tword2\nword3 word4\r\nword5"
        assert get_reading_duration(body) == 1

    def test_leading_and_trailing_whitespace(self):
        body = "   word " * 200 + "   "
        assert get_reading_duration(body) == 1

    def test_multiple_consecutive_spaces(self):
        body = "word     word     word"
        assert get_reading_duration(body) == 1

    # --- Boundary conditions ---

    def test_199_words_returns_one_minute(self):
        body = "word " * 199
        assert get_reading_duration(body) == 1

    def test_zero_words_returns_one(self):
        assert get_reading_duration("") == 1

    def test_very_large_word_count(self):
        body = "word " * 20000
        assert get_reading_duration(body) == 100

    def test_returns_integer_type(self):
        result = get_reading_duration("some example text here")
        assert isinstance(result, int)

    def test_return_value_never_below_one(self):
        for text in ["", " ", "\n", "\t", "word"]:
            assert get_reading_duration(text) >= 1

    # --- Special characters and punctuation ---

    def test_words_with_punctuation(self):
        body = "Hello, world! This is a test. " * 30
        result = get_reading_duration(body)
        assert result >= 1

    def test_numeric_content(self):
        body = "123 456 789 " * 100
        result = get_reading_duration(body)
        assert result >= 1

    def test_special_symbols(self):
        body = "@#$% ^&*() !@#$ %^&* " * 60
        result = get_reading_duration(body)
        assert result >= 1