import pytest
import math
from implementation import get_reading_duration


class TestGetReadingDuration:
    """Tests for the get_reading_duration function."""

    # --- Basic / happy path tests ---

    def test_empty_string_returns_one(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_returns_one(self):
        assert get_reading_duration("    ") == 1

    def test_single_word_returns_one(self):
        assert get_reading_duration("hello") == 1

    def test_short_paragraph_returns_one(self):
        text = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(text) == 1

    def test_exactly_200_words_returns_one(self):
        text = "word " * 200
        assert get_reading_duration(text) == 1

    def test_201_words_returns_two(self):
        text = "word " * 201
        assert get_reading_duration(text) == 2

    def test_400_words_returns_two(self):
        text = "word " * 400
        assert get_reading_duration(text) == 2

    def test_401_words_returns_three(self):
        text = "word " * 401
        assert get_reading_duration(text) == 3

    def test_450_words_returns_three(self):
        text = "word " * 450
        assert get_reading_duration(text) == 3

    def test_1000_words_returns_five(self):
        text = "word " * 1000
        assert get_reading_duration(text) == 5

    # --- Edge cases with whitespace ---

    def test_multiple_spaces_between_words(self):
        text = "word1    word2     word3"
        assert get_reading_duration(text) == 1

    def test_leading_and_trailing_whitespace(self):
        text = "   word1 word2 word3   "
        assert get_reading_duration(text) == 1

    def test_newlines_and_tabs_as_whitespace(self):
        text = "word1\nword2\tword3\r\nword4"
        assert get_reading_duration(text) == 1

    def test_only_newlines_returns_one(self):
        text = "\n\n\n\n"
        assert get_reading_duration(text) == 1

    def test_only_tabs_returns_one(self):
        text = "\t\t\t"
        assert get_reading_duration(text) == 1

    # --- Non-latin / unicode characters ---

    def test_chinese_text_counts_as_single_token_block(self):
        # No whitespace between Chinese characters -> counted as one "word"
        text = "这是一个测试博客文章内容"
        assert get_reading_duration(text) == 1

    def test_chinese_text_with_whitespace_separated_tokens(self):
        text = "这是 一个 测试 博客 文章 内容"
        assert get_reading_duration(text) == 1

    def test_mixed_latin_and_non_latin_text(self):
        text = "Hello 世界 this is 测试 text"
        assert get_reading_duration(text) == 1

    # --- Punctuation / special characters ---

    def test_punctuation_heavy_text(self):
        text = "Hello, world! This is a test... Isn't it great?"
        assert get_reading_duration(text) == 1

    def test_numbers_and_symbols_as_words(self):
        text = "123 456 789 $100 #hashtag @mention"
        assert get_reading_duration(text) == 1

    # --- Boundary / rounding correctness ---

    @pytest.mark.parametrize(
        "word_count,expected",
        [
            (1, 1),
            (199, 1),
            (200, 1),
            (201, 2),
            (399, 2),
            (400, 2),
            (401, 3),
            (600, 3),
            (601, 4),
            (800, 4),
            (801, 5),
        ],
    )
    def test_word_count_boundaries(self, word_count, expected):
        text = "word " * word_count
        assert get_reading_duration(text) == expected

    def test_return_type_is_int(self):
        result = get_reading_duration("some words here")
        assert isinstance(result, int)

    def test_never_returns_less_than_one(self):
        for text in ["", " ", "\n", "\t", "a"]:
            assert get_reading_duration(text) >= 1

    def test_consistency_with_manual_calculation(self):
        word_count = 733
        text = "word " * word_count
        expected = max(1, math.ceil(word_count / 200))
        assert get_reading_duration(text) == expected

    def test_large_input_performance(self):
        text = "word " * 1_000_000
        result = get_reading_duration(text)
        assert result == math.ceil(1_000_000 / 200)

    def test_single_very_long_word(self):
        text = "a" * 10000
        assert get_reading_duration(text) == 1

    def test_words_separated_by_various_whitespace_types(self):
        text = "one\ttwo\nthree four\r\nfive"
        assert get_reading_duration(text) == 1