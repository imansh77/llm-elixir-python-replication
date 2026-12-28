import math
import pytest

from implementation import get_reading_duration


class TestGetReadingDuration:
    """Tests for get_reading_duration function."""

    # --- Basic happy path tests ---

    def test_normal_short_paragraph_returns_one_minute(self):
        text = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(text) == 1

    def test_exactly_200_words_returns_one_minute(self):
        text = "word " * 200
        assert get_reading_duration(text) == 1

    def test_201_words_returns_two_minutes(self):
        text = "word " * 201
        assert get_reading_duration(text) == 2

    def test_400_words_returns_two_minutes(self):
        text = "word " * 400
        assert get_reading_duration(text) == 2

    def test_450_words_returns_three_minutes(self):
        text = "word " * 450
        assert get_reading_duration(text) == 3

    def test_1000_words_returns_five_minutes(self):
        text = "word " * 1000
        assert get_reading_duration(text) == 5

    def test_single_word_returns_one_minute(self):
        assert get_reading_duration("hello") == 1

    # --- Edge cases per specification ---

    def test_empty_string_returns_one(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_string_returns_one(self):
        assert get_reading_duration("    ") == 1

    def test_tabs_and_newlines_only_returns_one(self):
        assert get_reading_duration("\t\n\n\t   \n") == 1

    def test_none_like_input_not_expected_but_single_space(self):
        assert get_reading_duration(" ") == 1

    # --- Whitespace handling ---

    def test_multiple_spaces_between_words_counted_correctly(self):
        text = "word1     word2     word3"
        assert get_reading_duration(text) == 1

    def test_newlines_and_tabs_as_separators(self):
        text = "word1\nword2\tword3\nword4"
        assert get_reading_duration(text) == 1

    def test_leading_and_trailing_whitespace_ignored(self):
        text = "   word1 word2 word3   "
        assert get_reading_duration(text) == 1

    def test_mixed_whitespace_with_200_words(self):
        words = ["word"] * 200
        text = "\n".join(words)
        assert get_reading_duration(text) == 1

    # --- Non-latin / unicode characters ---

    def test_chinese_text_without_spaces_counts_as_one_word(self):
        text = "这是一个测试博客文章内容"
        # No whitespace, so entire string is treated as one "word"
        assert get_reading_duration(text) == 1

    def test_chinese_text_with_spaces(self):
        text = "这是 一个 测试 博客 文章"
        assert get_reading_duration(text) == 1

    def test_mixed_latin_and_non_latin_text(self):
        text = "Hello 世界 this is 测试 text"
        assert get_reading_duration(text) == 1

    # --- Boundary value tests ---

    def test_199_words_returns_one_minute(self):
        text = "word " * 199
        assert get_reading_duration(text) == 1

    def test_200_words_exact_boundary(self):
        text = "word " * 200
        assert get_reading_duration(text) == 1

    def test_401_words_returns_three_minutes(self):
        text = "word " * 401
        assert get_reading_duration(text) == 3

    def test_600_words_returns_three_minutes(self):
        text = "word " * 600
        assert get_reading_duration(text) == 3

    def test_601_words_returns_four_minutes(self):
        text = "word " * 601
        assert get_reading_duration(text) == 4

    # --- Large input tests ---

    def test_very_large_word_count(self):
        text = "word " * 100000
        expected = math.ceil(100000 / 200)
        assert get_reading_duration(text) == expected

    def test_large_word_count_returns_correct_minutes(self):
        text = "word " * 20000
        assert get_reading_duration(text) == 100

    # --- Return type checks ---

    def test_return_type_is_int(self):
        result = get_reading_duration("some words here")
        assert isinstance(result, int)

    def test_return_type_is_int_for_empty_string(self):
        result = get_reading_duration("")
        assert isinstance(result, int)

    def test_return_type_is_int_for_long_text(self):
        result = get_reading_duration("word " * 1000)
        assert isinstance(result, int)

    # --- Minimum value guarantee ---

    def test_result_never_less_than_one(self):
        test_cases = ["", "   ", "\n\t", "word", "word " * 199]
        for case in test_cases:
            assert get_reading_duration(case) >= 1

    # --- Punctuation and special characters ---

    def test_text_with_punctuation(self):
        text = "Hello, world! This is a test."
        assert get_reading_duration(text) == 1

    def test_text_with_numbers(self):
        text = "There are 123 apples and 456 oranges"
        assert get_reading_duration(text) == 1

    def test_text_with_special_characters(self):
        text = "email@example.com #hashtag @mention $100"
        assert get_reading_duration(text) == 1

    # --- Single character and minimal inputs ---

    def test_single_character(self):
        assert get_reading_duration("a") == 1

    def test_single_space_character(self):
        assert get_reading_duration(" ") == 1

    def test_single_newline_character(self):
        assert get_reading_duration("\n") == 1

    # --- Realistic blog post scenario ---

    def test_realistic_blog_post_500_words(self):
        text = " ".join(["word"] * 500)
        assert get_reading_duration(text) == 3

    def test_realistic_short_blog_post(self):
        text = "Welcome to my blog. Today I want to talk about testing."
        assert get_reading_duration(text) == 1

    # --- Consistency checks ---

    def test_consistent_results_for_same_input(self):
        text = "word " * 300
        result1 = get_reading_duration(text)
        result2 = get_reading_duration(text)
        assert result1 == result2

    def test_word_count_boundary_matches_math_ceil(self):
        for word_count in [1, 50, 199, 200, 201, 399, 400, 401, 1000]:
            text = "word " * word_count
            expected = max(1, math.ceil(word_count / 200))
            assert get_reading_duration(text) == expected