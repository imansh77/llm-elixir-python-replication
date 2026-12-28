import pytest
from implementation import get_reading_duration


class TestGetReadingDuration:
    """Tests for get_reading_duration function."""

    def test_empty_string(self):
        """Empty string should return minimum 1 minute."""
        assert get_reading_duration("") == 1

    def test_whitespace_only_string(self):
        """String with only whitespace should return 1 minute."""
        assert get_reading_duration("    ") == 1

    def test_tabs_and_newlines_only(self):
        """String with tabs and newlines only should return 1 minute."""
        assert get_reading_duration("\t\n\t\n") == 1

    def test_single_word(self):
        """A single word should return 1 minute."""
        assert get_reading_duration("hello") == 1

    def test_short_paragraph(self):
        """A short paragraph well under 200 words should return 1 minute."""
        body = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(body) == 1

    def test_exactly_200_words(self):
        """Exactly 200 words should return exactly 1 minute."""
        body = "word " * 200
        assert get_reading_duration(body) == 1

    def test_201_words_rounds_up_to_2(self):
        """201 words should round up to 2 minutes."""
        body = "word " * 201
        assert get_reading_duration(body) == 2

    def test_400_words_returns_2(self):
        """Exactly 400 words should return exactly 2 minutes."""
        body = "word " * 400
        assert get_reading_duration(body) == 2

    def test_401_words_returns_3(self):
        """401 words should round up to 3 minutes."""
        body = "word " * 401
        assert get_reading_duration(body) == 3

    def test_450_words_returns_3(self):
        """450 words should return 3 minutes (from spec example)."""
        body = "word " * 450
        assert get_reading_duration(body) == 3

    def test_600_words_returns_3(self):
        """Exactly 600 words should return exactly 3 minutes."""
        body = "word " * 600
        assert get_reading_duration(body) == 3

    def test_1000_words_returns_5(self):
        """1000 words should return exactly 5 minutes."""
        body = "word " * 1000
        assert get_reading_duration(body) == 5

    def test_large_word_count(self):
        """Very large word count should scale correctly."""
        body = "word " * 20000
        assert get_reading_duration(body) == 100

    def test_multiple_whitespace_between_words(self):
        """Multiple spaces between words should not affect word count."""
        body = "word1     word2     word3"
        assert get_reading_duration(body) == 1

    def test_newlines_as_separators(self):
        """Newlines should be treated as whitespace separators."""
        body = "word1\nword2\nword3\nword4"
        assert get_reading_duration(body) == 1

    def test_tabs_as_separators(self):
        """Tabs should be treated as whitespace separators."""
        body = "word1\tword2\tword3"
        assert get_reading_duration(body) == 1

    def test_mixed_whitespace_separators(self):
        """Mixed whitespace types should all be treated as separators."""
        body = "word1 \t word2\n\nword3   word4"
        assert get_reading_duration(body) == 1

    def test_leading_and_trailing_whitespace(self):
        """Leading and trailing whitespace should not affect word count."""
        body = "   word1 word2 word3   "
        assert get_reading_duration(body) == 1

    def test_non_latin_characters_chinese(self):
        """Chinese text without spaces counts as a single 'word' via whitespace split."""
        body = "这是一个测试博客文章的内容"
        assert get_reading_duration(body) == 1

    def test_non_latin_characters_with_spaces(self):
        """Chinese text with spaces should count words based on whitespace splitting."""
        body = "这是 一个 测试 博客 文章 的 内容"
        assert get_reading_duration(body) == 1

    def test_punctuation_does_not_break_words(self):
        """Punctuation attached to words should not increase word count."""
        body = "Hello, world! This is a test."
        assert get_reading_duration(body) == 1

    def test_single_long_string_no_spaces(self):
        """A single long string with no whitespace counts as one word."""
        body = "a" * 10000
        assert get_reading_duration(body) == 1

    def test_return_type_is_int(self):
        """The return value should always be an integer."""
        result = get_reading_duration("some words here")
        assert isinstance(result, int)

    def test_return_type_is_int_for_large_input(self):
        """The return value should be an integer even for large inputs."""
        result = get_reading_duration("word " * 10000)
        assert isinstance(result, int)

    def test_minimum_value_is_always_at_least_one(self):
        """The function should never return less than 1."""
        assert get_reading_duration("") >= 1
        assert get_reading_duration("a") >= 1
        assert get_reading_duration("   ") >= 1

    def test_numeric_content(self):
        """Numeric tokens separated by whitespace should count as words."""
        body = "123 456 789 000 111"
        assert get_reading_duration(body) == 1

    def test_mixed_content_words_and_numbers(self):
        """Mixed alphanumeric content should count properly."""
        body = "word1 123 word2 456 " * 50
        assert get_reading_duration(body) == 1

    def test_boundary_just_below_200_words(self):
        """199 words should still return 1 minute."""
        body = "word " * 199
        assert get_reading_duration(body) == 1

    def test_boundary_just_above_200_words(self):
        """200 words plus one more should return 2 minutes."""
        body = "word " * 200 + "extra"
        assert get_reading_duration(body) == 2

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
            (599, 3),
            (600, 3),
            (601, 4),
            (800, 4),
            (801, 5),
            (1000, 5),
        ],
    )
    def test_parametrized_word_counts(self, word_count, expected_minutes):
        """Parametrized test for various word counts and expected reading times."""
        body = "word " * word_count
        assert get_reading_duration(body) == expected_minutes

    def test_body_with_only_newline_characters(self):
        """Body containing only newline characters should return 1."""
        assert get_reading_duration("\n\n\n\n") == 1

    def test_single_character_body(self):
        """A single non-whitespace character should return 1."""
        assert get_reading_duration("a") == 1

    def test_words_with_special_characters(self):
        """Words containing special characters should still be counted properly."""
        body = "hello-world foo_bar baz@qux " * 100
        assert get_reading_duration(body) == 2