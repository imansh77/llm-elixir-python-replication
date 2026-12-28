import pytest
from implementation import get_reading_duration


class TestGetReadingDuration:
    """Test suite for get_reading_duration function."""

    def test_empty_string_returns_one(self):
        """An empty string should always return 1 minute."""
        assert get_reading_duration("") == 1

    def test_whitespace_only_returns_one(self):
        """Strings with only whitespace should return 1 minute."""
        assert get_reading_duration("    ") == 1

    def test_whitespace_various_types_returns_one(self):
        """Strings with tabs, newlines, and spaces should return 1 minute."""
        assert get_reading_duration("\t\n   \n\t") == 1

    def test_single_word_returns_one(self):
        """A single word should return the minimum of 1 minute."""
        assert get_reading_duration("hello") == 1

    def test_short_paragraph_returns_one(self):
        """A short paragraph well under 200 words should return 1 minute."""
        body = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(body) == 1

    def test_exactly_200_words_returns_one(self):
        """Exactly 200 words should return exactly 1 minute."""
        body = "word " * 200
        assert get_reading_duration(body) == 1

    def test_201_words_returns_two(self):
        """201 words should round up to 2 minutes."""
        body = "word " * 201
        assert get_reading_duration(body) == 2

    def test_400_words_returns_two(self):
        """Exactly 400 words should return exactly 2 minutes."""
        body = "word " * 400
        assert get_reading_duration(body) == 2

    def test_401_words_returns_three(self):
        """401 words should round up to 3 minutes."""
        body = "word " * 401
        assert get_reading_duration(body) == 3

    def test_450_words_returns_three(self):
        """450 words should round up to 3 minutes (matches spec example)."""
        assert get_reading_duration("word " * 450) == 3

    def test_600_words_returns_three(self):
        """Exactly 600 words should return exactly 3 minutes."""
        body = "word " * 600
        assert get_reading_duration(body) == 3

    def test_601_words_returns_four(self):
        """601 words should round up to 4 minutes."""
        body = "word " * 601
        assert get_reading_duration(body) == 4

    def test_large_word_count(self):
        """Test with a large number of words for performance and correctness."""
        body = "word " * 10000
        assert get_reading_duration(body) == 50

    def test_words_with_multiple_spaces_between(self):
        """Multiple spaces between words should not affect word count."""
        body = "word    word    word"
        assert get_reading_duration(body) == 1

    def test_words_with_newlines_and_tabs(self):
        """Words separated by newlines and tabs should be counted correctly."""
        body = "word\nword\tword\nword"
        assert get_reading_duration(body) == 1

    def test_leading_and_trailing_whitespace(self):
        """Leading and trailing whitespace should not affect word count."""
        body = "   word word word   "
        assert get_reading_duration(body) == 1

    def test_non_latin_characters_chinese(self):
        """Chinese text without spaces should be treated as a single word."""
        body = "这是一个测试博客文章的例子"
        assert get_reading_duration(body) == 1

    def test_non_latin_characters_with_spaces(self):
        """Chinese text with spaces should be split into multiple words."""
        body = " ".join(["测试"] * 250)
        assert get_reading_duration(body) == 2

    def test_mixed_language_content(self):
        """Mixed English and non-Latin content should be counted by whitespace."""
        body = "Hello world 你好世界 " * 50
        # Each repetition contributes 3 whitespace-separated tokens
        expected_words = 3 * 50
        expected_minutes = max(1, -(-expected_words // 200))
        assert get_reading_duration(body) == expected_minutes

    def test_single_character_words(self):
        """Many single-character words should still be counted correctly."""
        body = "a " * 500
        assert get_reading_duration(body) == 3

    def test_punctuation_as_part_of_words(self):
        """Punctuation attached to words should not affect word count."""
        body = "Hello, world! This is a test. " * 50
        words = len(body.split())
        expected = max(1, -(-words // 200))
        assert get_reading_duration(body) == expected

    def test_numbers_as_words(self):
        """Numeric tokens should be counted as words."""
        body = "123 456 789 " * 100
        assert get_reading_duration(body) == 2

    def test_special_characters_only(self):
        """Special character tokens should still be counted as words."""
        body = "@#$ %^& *()" * 50
        words = len(body.split())
        expected = max(1, -(-words // 200))
        assert get_reading_duration(body) == expected

    def test_return_type_is_int(self):
        """The return value should always be an integer."""
        result = get_reading_duration("some sample text here")
        assert isinstance(result, int)

    def test_return_type_is_int_for_empty(self):
        """The return value should be an integer even for empty input."""
        result = get_reading_duration("")
        assert isinstance(result, int)

    def test_minimum_value_is_always_one(self):
        """No input should ever produce a value less than 1."""
        test_cases = ["", " ", "\n", "\t", "word", "a"]
        for case in test_cases:
            assert get_reading_duration(case) >= 1

    def test_boundary_just_under_200_words(self):
        """199 words should still round up to 1 minute."""
        body = "word " * 199
        assert get_reading_duration(body) == 1

    def test_boundary_just_over_200_words(self):
        """200 words plus one extra should round up to 2 minutes."""
        body = "word " * 200 + "extra"
        assert get_reading_duration(body) == 2

    def test_very_long_single_word(self):
        """A very long single word should count as one word."""
        body = "a" * 10000
        assert get_reading_duration(body) == 1

    def test_consistent_results_for_same_input(self):
        """The function should be deterministic for identical inputs."""
        body = "This is a test sentence for consistency checking."
        result1 = get_reading_duration(body)
        result2 = get_reading_duration(body)
        assert result1 == result2

    @pytest.mark.parametrize("word_count,expected_minutes", [
        (1, 1),
        (100, 1),
        (200, 1),
        (201, 2),
        (399, 2),
        (400, 2),
        (401, 3),
        (1000, 5),
        (2000, 10),
    ])
    def test_parametrized_word_counts(self, word_count, expected_minutes):
        """Parametrized test for various word counts and expected minutes."""
        body = "word " * word_count
        assert get_reading_duration(body) == expected_minutes

    def test_none_words_edge_case_zero_words(self):
        """Zero words (empty split result) should return 1 minute."""
        assert get_reading_duration("") == 1

    def test_carriage_return_whitespace(self):
        """Carriage returns should be treated as whitespace."""
        body = "word\r\nword\r\nword"
        assert get_reading_duration(body) == 1

    def test_form_feed_and_vertical_tab_whitespace(self):
        """Form feed and vertical tab characters should be treated as whitespace."""
        body = "word\fword\vword"
        assert get_reading_duration(body) == 1