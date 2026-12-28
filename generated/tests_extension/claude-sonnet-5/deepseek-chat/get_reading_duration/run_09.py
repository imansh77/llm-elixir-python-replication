import math
import pytest

from implementation import get_reading_duration


class TestGetReadingDuration:
    """Test suite for get_reading_duration function."""

    def test_empty_string_returns_one(self):
        """Empty string should always return 1 minute."""
        assert get_reading_duration("") == 1

    def test_whitespace_only_returns_one(self):
        """Strings with excessive whitespace should return 1 minute."""
        assert get_reading_duration("    ") == 1

    def test_single_space(self):
        """A single space should behave like an empty string."""
        assert get_reading_duration(" ") == 1

    def test_multiple_whitespace_types(self):
        """Tabs and newlines used as whitespace should return 1 minute."""
        assert get_reading_duration("\t\n\t\n") == 1

    def test_normal_paragraph_short(self):
        """A short normal paragraph should take 1 minute."""
        result = get_reading_duration(
            "This is a simple blog post with about fifty words total ..."
        )
        assert result == 1

    def test_exactly_200_words(self):
        """Exactly 200 words should equal exactly 1 minute."""
        body = "word " * 200
        assert get_reading_duration(body) == 1

    def test_201_words_rounds_up_to_two(self):
        """201 words should round up to 2 minutes."""
        body = "word " * 201
        assert get_reading_duration(body) == 2

    def test_400_words_exactly_two_minutes(self):
        """400 words should equal exactly 2 minutes."""
        body = "word " * 400
        assert get_reading_duration(body) == 2

    def test_450_words_rounds_to_three(self):
        """450 words should round up to 3 minutes (per spec example)."""
        body = "word " * 450
        assert get_reading_duration(body) == 3

    def test_single_word(self):
        """A single word should return 1 minute."""
        assert get_reading_duration("hello") == 1

    def test_large_word_count(self):
        """Very large word counts should scale correctly."""
        word_count = 10000
        body = "word " * word_count
        expected = math.ceil(word_count / 200)
        assert get_reading_duration(body) == expected

    def test_non_latin_characters_chinese(self):
        """Non-latin text (e.g., Chinese) with no spaces counts as one word."""
        body = "这是一个测试博客文章的内容"
        # No whitespace separation, so it's treated as a single "word".
        assert get_reading_duration(body) == 1

    def test_non_latin_characters_with_spaces(self):
        """Non-latin text separated by spaces should count multiple words."""
        body = "这是 一个 测试 博客 文章 的 内容"
        words = body.split()
        expected = max(1, math.ceil(len(words) / 200))
        assert get_reading_duration(body) == expected

    def test_mixed_whitespace_and_words(self):
        """Words separated by various whitespace should be counted correctly."""
        body = "word1\tword2\nword3   word4"
        assert get_reading_duration(body) == 1

    def test_leading_and_trailing_whitespace(self):
        """Leading/trailing whitespace should not affect word count."""
        body = "   " + ("word " * 200) + "   "
        assert get_reading_duration(body) == 1

    def test_punctuation_counted_as_part_of_words(self):
        """Punctuation attached to words should still count as words."""
        body = "Hello, world! This is a test."
        words = body.split()
        expected = max(1, math.ceil(len(words) / 200))
        assert get_reading_duration(body) == expected

    def test_return_type_is_int(self):
        """The return value should always be an integer."""
        result = get_reading_duration("word " * 500)
        assert isinstance(result, int)

    def test_minimum_value_is_always_one(self):
        """No input should ever produce a result less than 1."""
        assert get_reading_duration("") >= 1
        assert get_reading_duration("a") >= 1
        assert get_reading_duration("a b c") >= 1

    @pytest.mark.parametrize(
        "word_count,expected_minutes",
        [
            (1, 1),
            (100, 1),
            (199, 1),
            (200, 1),
            (201, 2),
            (399, 2),
            (400, 2),
            (401, 3),
            (600, 3),
            (601, 4),
        ],
    )
    def test_word_count_to_minutes_mapping(self, word_count, expected_minutes):
        """Various word counts should map to the correct number of minutes."""
        body = "word " * word_count
        assert get_reading_duration(body) == expected_minutes

    def test_newline_separated_words(self):
        """Words separated only by newlines should be counted properly."""
        body = "\n".join(["word"] * 300)
        assert get_reading_duration(body) == 2

    def test_tab_separated_words(self):
        """Words separated only by tabs should be counted properly."""
        body = "\t".join(["word"] * 250)
        assert get_reading_duration(body) == 2

    def test_single_long_word_no_spaces(self):
        """A single very long string with no spaces should count as one word."""
        body = "a" * 10000
        assert get_reading_duration(body) == 1

    def test_none_like_falsy_but_valid_string(self):
        """Zero-length string edge case explicitly (duplicate check for clarity)."""
        assert get_reading_duration("") == 1