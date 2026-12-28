import math
import pytest

from implementation import get_reading_duration


class TestGetReadingDurationBasics:
    """Basic happy-path tests for get_reading_duration."""

    def test_normal_short_paragraph_returns_one(self):
        # Arrange
        body = "This is a simple blog post with about fifty words total ..."

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_long_post_450_words_returns_three(self):
        # Arrange
        body = "word " * 450

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 3

    def test_empty_string_returns_one(self):
        # Arrange
        body = ""

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_whitespace_only_returns_one(self):
        # Arrange
        body = "    "

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1


class TestGetReadingDurationWordCountBoundaries:
    """Tests around exact multiples and boundaries of WORDS_PER_MINUTE."""

    def test_exactly_200_words_returns_one(self):
        # Arrange
        body = "word " * 200

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_201_words_returns_two(self):
        # Arrange
        body = "word " * 201

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 2

    def test_exactly_400_words_returns_two(self):
        # Arrange
        body = "word " * 400

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 2

    def test_401_words_returns_three(self):
        # Arrange
        body = "word " * 401

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 3

    def test_single_word_returns_one(self):
        # Arrange
        body = "hello"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_199_words_returns_one(self):
        # Arrange
        body = "word " * 199

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1


class TestGetReadingDurationWhitespaceHandling:
    """Tests verifying whitespace-based word splitting behavior."""

    def test_multiple_spaces_between_words_counted_correctly(self):
        # Arrange
        body = "word1     word2     word3"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_newlines_and_tabs_treated_as_whitespace(self):
        # Arrange
        body = "word1\nword2\tword3\n\tword4"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_leading_and_trailing_whitespace_ignored(self):
        # Arrange
        body = "   word1 word2 word3   "

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_mixed_whitespace_large_word_count(self):
        # Arrange
        words = ["word"] * 500
        body = "\n\t ".join(words)

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 3


class TestGetReadingDurationNonLatinCharacters:
    """Tests involving non-latin scripts, per known edge cases."""

    def test_chinese_text_treated_as_single_token_without_spaces(self):
        # Arrange: Chinese text without spaces is one "word" by whitespace split
        body = "这是一个测试博客文章的内容用于测试阅读时间估算功能"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_chinese_text_with_spaces_counts_multiple_words(self):
        # Arrange
        body = " ".join(["测试"] * 250)

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 2

    def test_mixed_latin_and_non_latin_text(self):
        # Arrange
        body = "Hello 世界 this is a test 测试文本"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1


class TestGetReadingDurationReturnType:
    """Tests to ensure the correct return type is produced."""

    def test_return_type_is_int_for_normal_input(self):
        # Arrange
        body = "some words here"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert isinstance(result, int)

    def test_return_type_is_int_for_empty_input(self):
        # Arrange
        body = ""

        # Act
        result = get_reading_duration(body)

        # Assert
        assert isinstance(result, int)

    def test_return_type_is_int_for_large_input(self):
        # Arrange
        body = "word " * 10000

        # Act
        result = get_reading_duration(body)

        # Assert
        assert isinstance(result, int)


class TestGetReadingDurationLargeInputs:
    """Tests for scaling behavior with large word counts."""

    def test_very_large_word_count(self):
        # Arrange
        word_count = 200000  # exactly 1000 minutes
        body = "word " * word_count

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1000

    def test_very_large_word_count_with_remainder(self):
        # Arrange
        word_count = 200001  # 1000 minutes + 1 word remainder
        body = "word " * word_count

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1001

    def test_matches_manual_ceil_calculation(self):
        # Arrange
        word_count = 1234
        body = "word " * word_count
        expected = math.ceil(word_count / 200)

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == expected


class TestGetReadingDurationMinimumGuarantee:
    """Tests ensuring the minimum return value is always 1."""

    def test_never_returns_zero_or_negative(self):
        # Arrange
        bodies = ["", "   ", "\n\t", "a", "word " * 199]

        # Act & Assert
        for body in bodies:
            result = get_reading_duration(body)
            assert result >= 1

    def test_single_character_body(self):
        # Arrange
        body = "a"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_only_punctuation(self):
        # Arrange
        body = "!!! ??? ..."

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1