import math
import pytest

from implementation import get_reading_duration


class TestGetReadingDuration:
    """Tests for get_reading_duration function."""

    # --- Basic / happy path cases ---

    def test_empty_string_returns_1(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_returns_1(self):
        assert get_reading_duration("    ") == 1

    def test_single_word_returns_1(self):
        assert get_reading_duration("hello") == 1

    def test_short_sentence_returns_1(self):
        text = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(text) == 1

    def test_exactly_200_words_returns_1(self):
        text = "word " * 200
        assert get_reading_duration(text) == 1

    def test_201_words_returns_2(self):
        text = "word " * 201
        assert get_reading_duration(text) == 2

    def test_400_words_returns_2(self):
        text = "word " * 400
        assert get_reading_duration(text) == 2

    def test_401_words_returns_3(self):
        text = "word " * 401
        assert get_reading_duration(text) == 3

    def test_450_words_returns_3(self):
        text = "word " * 450
        assert get_reading_duration(text) == 3

    def test_600_words_returns_3(self):
        text = "word " * 600
        assert get_reading_duration(text) == 3

    def test_601_words_returns_4(self):
        text = "word " * 601
        assert get_reading_duration(text) == 4

    def test_1000_words_returns_5(self):
        text = "word " * 1000
        assert get_reading_duration(text) == 5

    # --- Whitespace handling ---

    def test_multiple_spaces_between_words(self):
        text = "word1     word2      word3"
        assert get_reading_duration(text) == 1

    def test_newlines_and_tabs_as_separators(self):
        text = "word1\nword2\tword3\n\nword4"
        assert get_reading_duration(text) == 1

    def test_leading_and_trailing_whitespace(self):
        text = "   " + "word " * 250 + "   "
        assert get_reading_duration(text) == 2

    def test_tabs_only_returns_1(self):
        assert get_reading_duration("\t\t\t") == 1

    def test_newlines_only_returns_1(self):
        assert get_reading_duration("\n\n\n") == 1

    def test_mixed_whitespace_only_returns_1(self):
        assert get_reading_duration(" \n\t \n ") == 1

    # --- Non-latin / unicode characters ---

    def test_chinese_text_treated_as_single_word_if_no_spaces(self):
        # Non-latin text without whitespace counts as a single "word"
        text = "这是一个测试博客文章的内容示例文本"
        assert get_reading_duration(text) == 1

    def test_chinese_text_with_spaces_counts_by_whitespace(self):
        text = " ".join(["字"] * 250)
        assert get_reading_duration(text) == 2

    def test_mixed_latin_and_non_latin_text(self):
        text = "Hello 世界 " * 150  # 300 whitespace-separated tokens
        assert get_reading_duration(text) == 2

    # --- Punctuation / special characters ---

    def test_punctuation_does_not_affect_word_split(self):
        text = "Hello, world! This is great."
        assert get_reading_duration(text) == 1

    def test_words_with_hyphens_counted_as_one_word(self):
        text = "well-known " * 250
        assert get_reading_duration(text) == 2

    def test_numbers_counted_as_words(self):
        text = "123 456 789 " * 100  # 300 tokens
        assert get_reading_duration(text) == 2

    # --- Return type checks ---

    def test_return_type_is_int(self):
        result = get_reading_duration("some words here")
        assert isinstance(result, int)

    def test_return_type_is_int_for_long_text(self):
        result = get_reading_duration("word " * 1000)
        assert isinstance(result, int)

    # --- Rounding behavior verification ---

    @pytest.mark.parametrize(
        "word_count,expected",
        [
            (1, 1),
            (199, 1),
            (200, 1),
            (200 + 1, 2),
            (399, 2),
            (400, 2),
            (401, 3),
            (799, 4),
            (800, 4),
            (801, 5),
        ],
    )
    def test_rounding_behavior_matches_ceil(self, word_count, expected):
        text = " ".join(["word"] * word_count)
        assert get_reading_duration(text) == expected

    def test_matches_math_ceil_formula_for_various_counts(self):
        for word_count in [0, 1, 50, 199, 200, 201, 999, 1000, 2001]:
            text = " ".join(["word"] * word_count)
            expected = max(math.ceil(word_count / 200), 1)
            assert get_reading_duration(text) == expected

    # --- Large input stress test ---

    def test_very_large_input(self):
        text = "word " * 100000
        expected = math.ceil(100000 / 200)
        assert get_reading_duration(text) == expected

    def test_never_returns_less_than_1(self):
        for text in ["", " ", "\n", "\t", "a", "word " * 5]:
            assert get_reading_duration(text) >= 1