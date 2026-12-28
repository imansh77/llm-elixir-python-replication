import pytest
from implementation import get_reading_duration


class TestGetReadingDuration:
    """Tests for get_reading_duration function."""

    def test_empty_string_returns_one(self):
        """An empty string should return the minimum of 1 minute."""
        assert get_reading_duration("") == 1

    def test_whitespace_only_returns_one(self):
        """A string with only whitespace should return 1 minute."""
        assert get_reading_duration("    ") == 1

    def test_whitespace_with_tabs_and_newlines_returns_one(self):
        """Whitespace including tabs and newlines should return 1 minute."""
        assert get_reading_duration("\t\n   \n\t") == 1

    def test_short_paragraph_returns_one(self):
        """A short paragraph well under 200 words should return 1 minute."""
        text = "This is a simple blog post with about fifty words total"
        assert get_reading_duration(text) == 1

    def test_exactly_200_words_returns_one(self):
        """Exactly 200 words should round up to 1 minute."""
        text = "word " * 200
        assert get_reading_duration(text) == 1

    def test_201_words_returns_two(self):
        """201 words should round up to 2 minutes."""
        text = "word " * 201
        assert get_reading_duration(text) == 2

    def test_400_words_returns_two(self):
        """Exactly 400 words should return 2 minutes."""
        text = "word " * 400
        assert get_reading_duration(text) == 2

    def test_401_words_returns_three(self):
        """401 words should round up to 3 minutes."""
        text = "word " * 401
        assert get_reading_duration(text) == 3

    def test_450_words_returns_three(self):
        """450 words should return 3 minutes as per specification example."""
        assert get_reading_duration("word " * 450) == 3

    def test_single_word_returns_one(self):
        """A single word should return the minimum of 1 minute."""
        assert get_reading_duration("hello") == 1

    def test_large_word_count(self):
        """A very large word count should compute correctly."""
        text = "word " * 10000
        expected = (10000 + 199) // 200
        assert get_reading_duration(text) == expected

    def test_non_latin_characters_chinese(self):
        """Non-latin text without spaces is treated as a single word."""
        text = "这是一个测试博客文章内容"
        assert get_reading_duration(text) == 1

    def test_non_latin_characters_with_spaces(self):
        """Non-latin text with spaces should count words by whitespace split."""
        text = "这是 一个 测试 博客 文章 内容"
        words = len(text.split())
        expected = max(1, (words + 199) // 200)
        assert get_reading_duration(text) == expected

    def test_multiple_spaces_between_words(self):
        """Multiple spaces between words should not affect word count."""
        text = "word    word    word"
        assert get_reading_duration(text) == 1

    def test_newlines_and_tabs_as_separators(self):
        """Words separated by newlines and tabs should be counted correctly."""
        text = "word\nword\tword\nword"
        assert get_reading_duration(text) == 1

    def test_leading_and_trailing_whitespace(self):
        """Leading and trailing whitespace should not affect word count."""
        text = "   word word word   "
        assert get_reading_duration(text) == 1

    def test_return_type_is_int(self):
        """The function should always return an integer."""
        result = get_reading_duration("word " * 300)
        assert isinstance(result, int)

    def test_minimum_value_always_at_least_one(self):
        """The function should never return less than 1 for any input."""
        assert get_reading_duration("") >= 1
        assert get_reading_duration(" ") >= 1
        assert get_reading_duration("a") >= 1

    def test_words_with_punctuation(self):
        """Words with punctuation are still counted as words when whitespace-split."""
        text = "Hello, world! This is a test."
        words = len(text.split())
        expected = max(1, (words + 199) // 200)
        assert get_reading_duration(text) == expected

    def test_single_long_word_counts_as_one_word(self):
        """A single very long word with no spaces counts as one word."""
        text = "a" * 1000
        assert get_reading_duration(text) == 1

    def test_boundary_just_below_200(self):
        """199 words should round up to 1 minute."""
        text = "word " * 199
        assert get_reading_duration(text) == 1

    def test_boundary_just_above_multiple_of_200(self):
        """601 words should round up to 4 minutes."""
        text = "word " * 601
        assert get_reading_duration(text) == 4

    def test_exact_multiple_of_200_various(self):
        """Exact multiples of 200 words should produce exact minute counts."""
        for multiplier in [1, 2, 3, 5, 10]:
            text = "word " * (200 * multiplier)
            assert get_reading_duration(text) == multiplier

    def test_mixed_whitespace_characters(self):
        """Mixed whitespace characters (spaces, tabs, newlines) between words."""
        text = "word\t \nword \t\nword\n\t "
        assert get_reading_duration(text) == 1