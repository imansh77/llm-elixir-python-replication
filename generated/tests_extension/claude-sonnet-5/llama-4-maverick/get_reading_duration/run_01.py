import math
import pytest

from implementation import get_reading_duration


class TestGetReadingDurationBasic:
    """Basic happy-path tests for get_reading_duration."""

    def test_short_paragraph_returns_one_minute(self):
        body = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(body) == 1

    def test_long_post_450_words_returns_three(self):
        body = "word " * 450
        assert get_reading_duration(body) == 3

    def test_exact_200_words_returns_one(self):
        body = "word " * 200
        assert get_reading_duration(body) == 1

    def test_201_words_returns_two(self):
        body = "word " * 201
        assert get_reading_duration(body) == 2

    def test_400_words_returns_two(self):
        body = "word " * 400
        assert get_reading_duration(body) == 2

    def test_401_words_returns_three(self):
        body = "word " * 401
        assert get_reading_duration(body) == 3


class TestGetReadingDurationEdgeCases:
    """Edge cases for get_reading_duration."""

    def test_empty_string_returns_one(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_returns_one(self):
        assert get_reading_duration("    ") == 1

    def test_single_newline_returns_one(self):
        assert get_reading_duration("\n") == 1

    def test_tabs_and_newlines_only_returns_one(self):
        assert get_reading_duration("\t\t\n\n   \t") == 1

    def test_single_word_returns_one(self):
        assert get_reading_duration("hello") == 1

    def test_two_words_returns_one(self):
        assert get_reading_duration("hello world") == 1


class TestGetReadingDurationWhitespaceHandling:
    """Tests focused on whitespace splitting behavior."""

    def test_multiple_spaces_between_words(self):
        body = "word1     word2     word3"
        assert get_reading_duration(body) == 1

    def test_leading_and_trailing_whitespace(self):
        body = "   word1 word2 word3   "
        assert get_reading_duration(body) == 1

    def test_mixed_whitespace_characters(self):
        body = "word1\tword2\nword3\r\nword4"
        assert get_reading_duration(body) == 1

    def test_newlines_between_paragraphs(self):
        body = "\n".join(["word"] * 300)
        assert get_reading_duration(body) == 2


class TestGetReadingDurationNonLatinCharacters:
    """Tests involving non-latin characters, per known edge cases."""

    def test_chinese_text_treated_as_single_word_if_no_spaces(self):
        body = "这是一个测试博客文章的内容"
        # No whitespace, so this counts as a single "word"
        assert get_reading_duration(body) == 1

    def test_chinese_text_with_spaces(self):
        body = "这是 一个 测试 博客 文章 的 内容"
        assert get_reading_duration(body) == 1

    def test_mixed_latin_and_non_latin_text(self):
        body = "Hello world 你好世界 " * 100
        # 300 whitespace tokens -> ceil(300/200) = 2
        assert get_reading_duration(body) == 2


class TestGetReadingDurationReturnType:
    """Ensure the function returns proper integer types."""

    def test_return_type_is_int_for_empty(self):
        result = get_reading_duration("")
        assert isinstance(result, int)

    def test_return_type_is_int_for_normal_text(self):
        result = get_reading_duration("word " * 500)
        assert isinstance(result, int)

    def test_return_type_is_int_for_whitespace(self):
        result = get_reading_duration("   ")
        assert isinstance(result, int)


class TestGetReadingDurationBoundaryValues:
    """Boundary tests around multiples of 200 words."""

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
            (600, 3),
            (601, 4),
            (1000, 5),
        ],
    )
    def test_word_count_boundaries(self, word_count, expected):
        body = " ".join(["word"] * word_count)
        assert get_reading_duration(body) == expected

    def test_matches_math_ceil_formula(self):
        body = "word " * 1234
        word_count = len(body.split())
        expected = max(1, math.ceil(word_count / 200))
        assert get_reading_duration(body) == expected


class TestGetReadingDurationLargeInputs:
    """Performance/large-scale sanity checks."""

    def test_very_large_word_count(self):
        body = "word " * 1_000_000
        expected = math.ceil(1_000_000 / 200)
        assert get_reading_duration(body) == expected

    def test_large_input_never_below_one(self):
        body = "a"
        assert get_reading_duration(body) >= 1


class TestGetReadingDurationSpecialContent:
    """Tests with punctuation, numbers, and special characters."""

    def test_punctuation_counted_as_words_if_whitespace_separated(self):
        body = "Hello, world! This is great."
        assert get_reading_duration(body) == 1

    def test_numbers_in_text(self):
        body = "123 456 789 " * 100
        assert get_reading_duration(body) == 2

    def test_special_characters_and_symbols(self):
        body = "@#$% &*() ^&*!" * 100
        # each token counted as word
        word_count = len(body.split())
        expected = max(1, math.ceil(word_count / 200))
        assert get_reading_duration(body) == expected