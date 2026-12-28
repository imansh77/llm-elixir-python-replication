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

    def test_various_whitespace_only_returns_one(self):
        # Arrange
        body = "\t\n\t\n   \n"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_normal_paragraph_short(self):
        # Arrange
        body = "This is a simple blog post with about fifty words total ..."

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_long_post_450_words(self):
        # Arrange
        body = "word " * 450

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 3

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

    def test_single_character_returns_one(self):
        # Arrange
        body = "a"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_1000_words_returns_five(self):
        # Arrange
        body = "word " * 1000

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 5

    def test_non_latin_characters_chinese(self):
        # Arrange
        body = "你好世界 这是一个测试"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_non_latin_characters_no_whitespace(self):
        # Arrange - single token with no whitespace, counted as one "word"
        body = "你好世界这是一个测试没有空格"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_mixed_whitespace_types(self):
        # Arrange
        body = "word1\tword2\nword3\r\nword4    word5"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_leading_and_trailing_whitespace(self):
        # Arrange
        body = "   word1 word2 word3   "

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_newlines_between_words(self):
        # Arrange
        body = "\n".join(["word"] * 300)

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 2

    def test_result_is_integer_type(self):
        # Arrange
        body = "word " * 450

        # Act
        result = get_reading_duration(body)

        # Assert
        assert isinstance(result, int)

    def test_result_is_integer_type_for_empty_string(self):
        # Arrange
        body = ""

        # Act
        result = get_reading_duration(body)

        # Assert
        assert isinstance(result, int)

    def test_never_returns_less_than_one(self):
        # Arrange
        bodies = ["", " ", "\n", "\t", "a", "word " * 199]

        # Act & Assert
        for body in bodies:
            assert get_reading_duration(body) >= 1

    def test_large_word_count(self):
        # Arrange
        body = "word " * 10000

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 50

    def test_words_with_punctuation(self):
        # Arrange
        body = "Hello, world! This is a test. Isn't it great?"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_numeric_content(self):
        # Arrange
        body = "123 456 789 " * 100

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 2

    def test_single_long_word_no_spaces(self):
        # Arrange
        body = "a" * 10000

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    @pytest.mark.parametrize("word_count,expected", [
        (1, 1),
        (100, 1),
        (200, 1),
        (201, 2),
        (399, 2),
        (400, 2),
        (401, 3),
        (600, 3),
        (601, 4),
        (800, 4),
        (801, 5),
    ])
    def test_parametrized_word_counts(self, word_count, expected):
        # Arrange
        body = "word " * word_count

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == expected

    def test_body_with_only_special_characters(self):
        # Arrange
        body = "!@# $%^ &*( )_+"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_consistent_output_for_same_input(self):
        # Arrange
        body = "This is a test sentence for consistency checking."

        # Act
        result1 = get_reading_duration(body)
        result2 = get_reading_duration(body)

        # Assert
        assert result1 == result2

    def test_multiple_spaces_between_words(self):
        # Arrange
        body = "word1          word2          word3"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1