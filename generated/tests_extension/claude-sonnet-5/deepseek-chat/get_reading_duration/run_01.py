import math
import pytest

from implementation import get_reading_duration


class TestGetReadingDuration:
    """Test suite for get_reading_duration function."""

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

    def test_whitespace_with_tabs_and_newlines_returns_one(self):
        # Arrange
        body = "\t\n\n   \t  "

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_short_paragraph_returns_one(self):
        # Arrange
        body = "This is a simple blog post with about fifty words total"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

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

    def test_400_words_returns_two(self):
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

    def test_450_words_returns_three(self):
        # Arrange
        body = "word " * 450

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

    def test_single_character_returns_one(self):
        # Arrange
        body = "a"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_large_word_count_returns_correct_minutes(self):
        # Arrange
        body = "word " * 2000

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == math.ceil(2000 / 200)
        assert result == 10

    def test_word_count_just_above_multiple_of_200(self):
        # Arrange
        body = "word " * 601

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 4

    def test_non_latin_characters_chinese_text(self):
        # Arrange
        # Chinese text without spaces is treated as a single "word" via whitespace split
        body = "这是一个测试博客文章的内容"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_non_latin_characters_with_spaces(self):
        # Arrange
        body = "这是 一个 测试 博客 文章"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_mixed_whitespace_types_between_words(self):
        # Arrange
        body = "word1\tword2\nword3   word4\r\nword5"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_multiple_consecutive_spaces_do_not_inflate_count(self):
        # Arrange
        body = "word " * 200 + "    " * 50  # extra whitespace shouldn't count as words

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_leading_and_trailing_whitespace_ignored(self):
        # Arrange
        body = "   word word word   "

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_result_is_always_integer_type(self):
        # Arrange
        body = "word " * 500

        # Act
        result = get_reading_duration(body)

        # Assert
        assert isinstance(result, int)

    def test_result_is_never_less_than_one(self):
        # Arrange
        bodies = ["", " ", "\n", "\t", "word", "a b c"]

        # Act & Assert
        for body in bodies:
            assert get_reading_duration(body) >= 1

    def test_punctuation_counted_as_words_if_whitespace_separated(self):
        # Arrange
        body = "Hello, world! This is great."

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_numbers_counted_as_words(self):
        # Arrange
        body = "123 456 789 " * 100  # 300 numeric tokens

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 2

    def test_very_long_single_token_counts_as_one_word(self):
        # Arrange
        body = "a" * 10000  # one long token with no whitespace

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    @pytest.mark.parametrize(
        "word_count,expected_minutes",
        [
            (1, 1),
            (199, 1),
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
    def test_parametrized_word_counts(self, word_count, expected_minutes):
        # Arrange
        body = "word " * word_count

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == expected_minutes

    def test_none_like_falsy_but_valid_string_input(self):
        # Arrange
        body = "0"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1