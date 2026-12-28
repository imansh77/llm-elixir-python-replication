import math
import pytest

from implementation import get_reading_duration


class TestGetReadingDuration:
    """Test suite for get_reading_duration function."""

    # -------------------- Basic / Happy Path Cases --------------------

    def test_normal_paragraph_returns_one_minute(self):
        """A short paragraph well under 200 words should return 1 minute."""
        text = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(text) == 1

    def test_long_post_returns_three_minutes(self):
        """450 words at 200 wpm should round up to 3 minutes."""
        text = "word " * 450
        assert get_reading_duration(text) == 3

    def test_exactly_200_words_returns_one_minute(self):
        """Exactly 200 words should return exactly 1 minute."""
        text = "word " * 200
        assert get_reading_duration(text) == 1

    def test_exactly_201_words_returns_two_minutes(self):
        """201 words should round up to 2 minutes."""
        text = "word " * 201
        assert get_reading_duration(text) == 2

    def test_exactly_400_words_returns_two_minutes(self):
        """Exactly 400 words should return exactly 2 minutes."""
        text = "word " * 400
        assert get_reading_duration(text) == 2

    def test_exactly_401_words_returns_three_minutes(self):
        """401 words should round up to 3 minutes."""
        text = "word " * 401
        assert get_reading_duration(text) == 3

    # -------------------- Edge Cases --------------------

    def test_empty_string_returns_one(self):
        """Empty string should return the minimum of 1 minute."""
        assert get_reading_duration("") == 1

    def test_whitespace_only_returns_one(self):
        """A string with only whitespace should return 1 minute."""
        assert get_reading_duration("    ") == 1

    def test_whitespace_variety_returns_one(self):
        """Mixed whitespace characters (tabs, newlines) should return 1 minute."""
        assert get_reading_duration("\t\n  \n\t") == 1

    def test_single_word_returns_one(self):
        """A single word should return 1 minute."""
        assert get_reading_duration("hello") == 1

    def test_single_character_returns_one(self):
        """A single character should return 1 minute."""
        assert get_reading_duration("a") == 1

    # -------------------- Non-latin / Unicode Cases --------------------

    def test_chinese_text_without_spaces_counts_as_one_word(self):
        """Chinese text without spaces is treated as a single 'word' due to whitespace splitting."""
        text = "这是一个测试博客文章的内容示例"
        assert get_reading_duration(text) == 1

    def test_chinese_text_with_spaces_counts_multiple_words(self):
        """Chinese text with spaces should be split into multiple tokens."""
        text = "这 是 一个 测试 博客 文章"
        words = text.split()
        expected = max(1, math.ceil(len(words) / 200))
        assert get_reading_duration(text) == expected

    def test_mixed_unicode_and_latin_text(self):
        """Mixed unicode and latin words should be counted together."""
        text = "hello 世界 world 测试 " * 50
        words = text.split()
        expected = max(1, math.ceil(len(words) / 200))
        assert get_reading_duration(text) == expected

    def test_emoji_text_counts_as_words(self):
        """Emoji separated by whitespace should count as words."""
        text = "😀 😃 😄 😁 😆"
        words = text.split()
        expected = max(1, math.ceil(len(words) / 200))
        assert get_reading_duration(text) == expected

    # -------------------- Large Input Cases --------------------

    def test_very_large_word_count(self):
        """A very large number of words should compute correct rounded minutes."""
        text = "word " * 10000
        expected = math.ceil(10000 / 200)
        assert get_reading_duration(text) == expected

    def test_word_count_just_below_multiple_of_200(self):
        """199 words should still round up to 1 minute."""
        text = "word " * 199
        assert get_reading_duration(text) == 1

    def test_word_count_just_above_multiple_of_200(self):
        """599 words should round up to 3 minutes."""
        text = "word " * 599
        expected = math.ceil(599 / 200)
        assert get_reading_duration(text) == expected

    # -------------------- Formatting / Whitespace Handling --------------------

    def test_multiple_spaces_between_words(self):
        """Multiple spaces between words should not affect word count."""
        text = "word1     word2          word3"
        assert get_reading_duration(text) == 1

    def test_newlines_and_tabs_as_separators(self):
        """Words separated by newlines and tabs should be counted correctly."""
        text = "word1\nword2\tword3\n\nword4"
        words = text.split()
        expected = max(1, math.ceil(len(words) / 200))
        assert get_reading_duration(text) == expected

    def test_leading_and_trailing_whitespace_ignored(self):
        """Leading and trailing whitespace should not affect word count."""
        text = "   word1 word2 word3   "
        assert get_reading_duration(text) == 1

    # -------------------- Return Type Checks --------------------

    def test_return_type_is_int(self):
        """The function should always return an int."""
        result = get_reading_duration("some sample text here")
        assert isinstance(result, int)

    def test_return_type_is_int_for_empty_string(self):
        """The function should return an int even for empty input."""
        result = get_reading_duration("")
        assert isinstance(result, int)

    def test_minimum_value_is_always_one(self):
        """The function should never return less than 1."""
        assert get_reading_duration("") >= 1
        assert get_reading_duration("a") >= 1
        assert get_reading_duration("   ") >= 1

    # -------------------- Parametrized Cases --------------------

    @pytest.mark.parametrize(
        "word_count,expected_minutes",
        [
            (1, 1),
            (100, 1),
            (200, 1),
            (201, 2),
            (399, 2),
            (400, 2),
            (401, 3),
            (600, 3),
            (601, 4),
            (1000, 5),
        ],
    )
    def test_various_word_counts(self, word_count, expected_minutes):
        """Parametrized test for various word counts and their expected minutes."""
        text = "word " * word_count
        assert get_reading_duration(text) == expected_minutes

    @pytest.mark.parametrize(
        "text",
        [
            "",
            " ",
            "\n",
            "\t",
            "     \n\t   ",
        ],
    )
    def test_various_empty_or_whitespace_inputs_return_one(self, text):
        """Parametrized test ensuring all forms of empty/whitespace input return 1."""
        assert get_reading_duration(text) == 1