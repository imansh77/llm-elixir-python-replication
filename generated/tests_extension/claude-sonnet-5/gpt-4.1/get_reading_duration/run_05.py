import math
import pytest

from implementation import get_reading_duration


class TestGetReadingDurationBasic:
    """Basic happy-path tests for get_reading_duration."""

    def test_empty_string_returns_1(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_returns_1(self):
        assert get_reading_duration("    ") == 1

    def test_single_word_returns_1(self):
        assert get_reading_duration("word") == 1

    def test_short_paragraph_returns_1(self):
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

    def test_450_words_returns_3(self):
        text = "word " * 450
        assert get_reading_duration(text) == 3

    def test_600_words_returns_3(self):
        text = "word " * 600
        assert get_reading_duration(text) == 3

    def test_601_words_returns_4(self):
        text = "word " * 601
        assert get_reading_duration(text) == 4


class TestGetReadingDurationEdgeCases:
    """Edge cases as described in the specification."""

    def test_none_like_empty_input(self):
        assert get_reading_duration("") == 1

    def test_tabs_and_newlines_only(self):
        assert get_reading_duration("\t\n\t\n   \t") == 1

    def test_single_character(self):
        assert get_reading_duration("a") == 1

    def test_multiple_whitespace_between_words(self):
        text = "word1     word2\t\tword3\n\nword4"
        assert get_reading_duration(text) == 1

    def test_leading_and_trailing_whitespace(self):
        text = "   " + "word " * 200 + "   "
        assert get_reading_duration(text) == 1

    def test_non_latin_characters_chinese(self):
        # Chinese text without spaces counts as a single "word" via split()
        text = "这是一个测试文本用于阅读时间的计算"
        assert get_reading_duration(text) == 1

    def test_non_latin_characters_with_spaces(self):
        text = "这是 一个 测试 文本 用于 阅读 时间 的 计算"
        result = get_reading_duration(text)
        assert result == 1

    def test_mixed_language_content(self):
        text = "Hello world 你好世界 " * 100
        result = get_reading_duration(text)
        assert isinstance(result, int)
        assert result >= 1


class TestGetReadingDurationBoundaries:
    """Boundary tests around multiples of 200 words."""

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
            (599, 3),
            (600, 3),
            (601, 4),
            (1000, 5),
            (1999, 10),
            (2000, 10),
            (2001, 11),
        ],
    )
    def test_word_count_boundaries(self, word_count, expected):
        text = "word " * word_count
        assert get_reading_duration(text) == expected

    def test_matches_math_ceil_formula(self):
        for word_count in [1, 50, 199, 200, 201, 500, 999, 1000, 1001]:
            text = "word " * word_count
            expected = max(1, math.ceil(word_count / 200))
            assert get_reading_duration(text) == expected


class TestGetReadingDurationReturnType:
    """Ensure the function always returns an int."""

    def test_return_type_is_int_empty(self):
        assert isinstance(get_reading_duration(""), int)

    def test_return_type_is_int_short_text(self):
        assert isinstance(get_reading_duration("hello world"), int)

    def test_return_type_is_int_long_text(self):
        assert isinstance(get_reading_duration("word " * 1000), int)

    def test_minimum_value_is_always_1_or_more(self):
        inputs = ["", "   ", "one", "word " * 5000]
        for text in inputs:
            assert get_reading_duration(text) >= 1


class TestGetReadingDurationRealisticContent:
    """Tests using more realistic blog-post-like content."""

    def test_realistic_short_post(self):
        text = (
            "Today we're excited to announce a new feature that will "
            "help improve your workflow and productivity."
        )
        result = get_reading_duration(text)
        assert result == 1

    def test_realistic_long_post(self):
        paragraph = (
            "In this comprehensive guide, we will explore the various "
            "aspects of software testing, including unit tests, integration "
            "tests, and end-to-end tests. We will also discuss best practices "
            "for writing maintainable and reliable test suites. "
        )
        # Repeat to exceed 200 words significantly
        text = paragraph * 20
        word_count = len(text.split())
        expected = max(1, math.ceil(word_count / 200))
        assert get_reading_duration(text) == expected

    def test_post_with_punctuation_and_special_chars(self):
        text = "Hello, world! This is a test... Does punctuation affect word count? Yes/No."
        result = get_reading_duration(text)
        assert result == 1

    def test_post_with_numbers_and_symbols(self):
        text = "The price is $100.50 for 3 items (approx. 33.5% off) #sale @store"
        result = get_reading_duration(text)
        assert result == 1


class TestGetReadingDurationConsistency:
    """Consistency and determinism checks."""

    def test_deterministic_output(self):
        text = "word " * 350
        result1 = get_reading_duration(text)
        result2 = get_reading_duration(text)
        assert result1 == result2

    def test_word_count_independent_of_word_length(self):
        short_words = "a " * 250
        long_words = "supercalifragilisticexpialidocious " * 250
        assert get_reading_duration(short_words) == get_reading_duration(long_words)

    def test_increasing_word_count_never_decreases_duration(self):
        durations = []
        for count in [0, 100, 200, 300, 400, 500]:
            text = "word " * count
            durations.append(get_reading_duration(text))
        assert durations == sorted(durations)