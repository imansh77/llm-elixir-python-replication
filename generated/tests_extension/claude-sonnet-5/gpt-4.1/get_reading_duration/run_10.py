import pytest
from implementation import get_reading_duration


class TestGetReadingDuration:
    """Test suite for get_reading_duration function."""

    def test_empty_string_returns_one(self):
        """Empty string should return minimum reading time of 1."""
        assert get_reading_duration("") == 1

    def test_whitespace_only_returns_one(self):
        """Strings with only whitespace should return minimum reading time of 1."""
        assert get_reading_duration("    ") == 1

    def test_whitespace_variety_returns_one(self):
        """Strings with tabs and newlines only should return minimum reading time of 1."""
        assert get_reading_duration("\t\n  \n\t") == 1

    def test_short_normal_paragraph(self):
        """A short paragraph well under 200 words should return 1 minute."""
        text = "This is a simple blog post with about fifty words total that describes something interesting"
        assert get_reading_duration(text) == 1

    def test_exactly_200_words(self):
        """Exactly 200 words should return exactly 1 minute."""
        text = "word " * 200
        assert get_reading_duration(text) == 1

    def test_201_words_rounds_up_to_two(self):
        """201 words should round up to 2 minutes."""
        text = "word " * 201
        assert get_reading_duration(text) == 2

    def test_400_words_returns_two_minutes(self):
        """Exactly 400 words should return exactly 2 minutes."""
        text = "word " * 400
        assert get_reading_duration(text) == 2

    def test_450_words_returns_three_minutes(self):
        """450 words should round up to 3 minutes."""
        text = "word " * 450
        assert get_reading_duration(text) == 3

    def test_single_word(self):
        """A single word should return minimum of 1 minute."""
        assert get_reading_duration("hello") == 1

    def test_single_character(self):
        """A single character should return minimum of 1 minute."""
        assert get_reading_duration("a") == 1

    def test_large_word_count(self):
        """A very large word count should scale correctly."""
        text = "word " * 2000
        assert get_reading_duration(text) == 10

    def test_word_count_just_above_multiple_of_200(self):
        """One word above a multiple of 200 should round up an extra minute."""
        text = "word " * 601
        assert get_reading_duration(text) == 4

    def test_excessive_internal_whitespace(self):
        """Multiple spaces between words shouldn't affect word count."""
        text = "word     word     word"
        assert get_reading_duration(text) == 1

    def test_newlines_and_tabs_as_separators(self):
        """Newlines and tabs should be treated as whitespace separators."""
        text = "word\nword\tword\nword"
        assert get_reading_duration(text) == 1

    def test_leading_and_trailing_whitespace(self):
        """Leading and trailing whitespace should not affect word count."""
        text = "   word word word   "
        assert get_reading_duration(text) == 1

    def test_non_latin_characters_chinese(self):
        """Non-latin characters without spaces are counted as a single word."""
        text = "这是一个测试"
        assert get_reading_duration(text) == 1

    def test_non_latin_characters_with_spaces(self):
        """Non-latin characters separated by spaces should count as multiple words."""
        text = "这 是 一 个 测 试 " * 40  # 240 tokens
        result = get_reading_duration(text)
        assert result == 2

    def test_mixed_language_content(self):
        """Mixed language content should count whitespace-separated tokens."""
        text = "Hello 世界 this is a test 测试"
        assert get_reading_duration(text) == 1

    def test_punctuation_does_not_break_words(self):
        """Punctuation attached to words should not create extra word counts."""
        text = "Hello, world! This is a test."
        assert get_reading_duration(text) == 1

    def test_return_type_is_int(self):
        """Function should always return an int type."""
        result = get_reading_duration("some sample text here")
        assert isinstance(result, int)

    def test_return_type_is_int_for_empty(self):
        """Function should return int type even for empty input."""
        result = get_reading_duration("")
        assert isinstance(result, int)

    def test_never_returns_less_than_one(self):
        """Function should never return a value less than 1."""
        test_cases = ["", "   ", "\n\t", "a", "word " * 1000]
        for case in test_cases:
            assert get_reading_duration(case) >= 1

    def test_word_boundary_199_words(self):
        """199 words should still return 1 minute."""
        text = "word " * 199
        assert get_reading_duration(text) == 1

    def test_single_long_string_no_spaces(self):
        """A single very long string with no spaces counts as one word."""
        text = "a" * 10000
        assert get_reading_duration(text) == 1

    def test_numeric_content(self):
        """Numeric content should be counted as words too."""
        text = "123 456 789 " * 100  # 300 words
        assert get_reading_duration(text) == 2

    def test_special_characters_only(self):
        """Special characters separated by whitespace count as words."""
        text = "@#$ %^& *() " * 100  # 200 tokens
        assert get_reading_duration(text) == 1

    def test_consistent_output_for_same_input(self):
        """Function should be deterministic - same input yields same output."""
        text = "This is a consistent test " * 50
        result1 = get_reading_duration(text)
        result2 = get_reading_duration(text)
        assert result1 == result2

    def test_realistic_blog_post(self):
        """Test with a more realistic blog post length (approx 600 words)."""
        text = "This is a sentence with several words in it. " * 100
        result = get_reading_duration(text)
        assert result >= 1
        assert isinstance(result, int)