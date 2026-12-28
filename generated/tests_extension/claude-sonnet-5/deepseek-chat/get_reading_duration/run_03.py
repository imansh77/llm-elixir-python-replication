import math
import pytest

from implementation import get_reading_duration


class TestGetReadingDurationBasic:
    """Tests for basic/happy path scenarios."""

    def test_short_sentence_returns_one_minute(self):
        # Arrange
        body = "This is a simple blog post with about fifty words total"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_normal_paragraph_under_200_words_returns_one(self):
        # Arrange
        body = "word " * 100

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

    def test_450_words_returns_three(self):
        # Arrange
        body = "word " * 450

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 3

    def test_1000_words_returns_five(self):
        # Arrange
        body = "word " * 1000

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 5


class TestGetReadingDurationEdgeCases:
    """Tests for edge cases involving empty or whitespace-only input."""

    def test_empty_string_returns_one(self):
        # Arrange
        body = ""

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_whitespace_only_string_returns_one(self):
        # Arrange
        body = "    "

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_tabs_and_newlines_only_returns_one(self):
        # Arrange
        body = "\t\t\n\n   \n"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_single_word_returns_one(self):
        # Arrange
        body = "Hello"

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


class TestGetReadingDurationWhitespaceHandling:
    """Tests to ensure whitespace splitting behaves as expected."""

    def test_multiple_spaces_between_words(self):
        # Arrange
        body = "word1     word2     word3"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_newlines_between_words(self):
        # Arrange
        body = "word1\nword2\nword3\nword4"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_mixed_whitespace_characters(self):
        # Arrange
        body = "word1\tword2\nword3 word4\r\nword5"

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

    def test_leading_trailing_whitespace_does_not_add_words(self):
        # Arrange
        body_with_padding = "   " + ("word " * 200) + "   "
        body_without_padding = "word " * 200

        # Act
        result_with_padding = get_reading_duration(body_with_padding)
        result_without_padding = get_reading_duration(body_without_padding)

        # Assert
        assert result_with_padding == result_without_padding == 1


class TestGetReadingDurationNonLatinCharacters:
    """Tests involving non-latin characters where whitespace splitting may
    affect accuracy, per spec's known edge cases."""

    def test_chinese_text_without_spaces_counts_as_one_word(self):
        # Arrange
        body = "这是一个测试博客文章的内容"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_chinese_text_with_spaces_counts_multiple_words(self):
        # Arrange
        body = "这是 一个 测试 博客 文章 的 内容"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_mixed_latin_and_non_latin_text(self):
        # Arrange
        body = "Hello 世界 this is a test 测试"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1


class TestGetReadingDurationBoundaryConditions:
    """Tests for boundary conditions around word count thresholds."""

    @pytest.mark.parametrize("word_count,expected", [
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
        (800, 4),
        (801, 5),
    ])
    def test_word_count_boundaries(self, word_count, expected):
        # Arrange
        body = "word " * word_count

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == expected

    def test_computation_matches_manual_ceil_calculation(self):
        # Arrange
        word_count = 733
        body = "word " * word_count

        # Act
        result = get_reading_duration(body)

        # Assert
        expected = max(1, math.ceil(word_count / 200))
        assert result == expected


class TestGetReadingDurationReturnType:
    """Tests to verify return type correctness."""

    def test_return_type_is_int(self):
        # Arrange
        body = "word " * 300

        # Act
        result = get_reading_duration(body)

        # Assert
        assert isinstance(result, int)

    def test_return_type_is_int_for_empty_string(self):
        # Arrange
        body = ""

        # Act
        result = get_reading_duration(body)

        # Assert
        assert isinstance(result, int)

    def test_result_is_never_less_than_one(self):
        # Arrange
        bodies = ["", "   ", "one", "word " * 50, "word " * 199]

        # Act & Assert
        for body in bodies:
            assert get_reading_duration(body) >= 1


class TestGetReadingDurationLargeInputs:
    """Tests for large input sizes."""

    def test_very_large_word_count(self):
        # Arrange
        word_count = 1_000_000
        body = "word " * word_count

        # Act
        result = get_reading_duration(body)

        # Assert
        expected = math.ceil(word_count / 200)
        assert result == expected

    def test_large_input_with_punctuation(self):
        # Arrange
        body = ("This is a sentence with punctuation! Does it work, correctly? "
                 "Yes, it should.") * 50

        # Act
        result = get_reading_duration(body)

        # Assert
        word_count = len(body.split())
        expected = max(1, math.ceil(word_count / 200))
        assert result == expected