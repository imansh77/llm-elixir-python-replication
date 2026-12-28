# test_get_reading_duration.py

import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    @pytest.mark.parametrize(
        "body,expected",
        [
            ("", 1),  # empty string
            ("    ", 1),  # whitespace only
            ("\n\t  \n", 1),  # whitespace with newlines/tabs
            ("word", 1),  # single word
            ("two words", 1),  # two words
            ("This is a simple blog post with about fifty words total.", 1),  # short paragraph
            ("word " * 199, 1),  # just under 200 words
            ("word " * 200, 1),  # exactly 200 words
            ("word " * 201, 2),  # just over 200 words
            ("word " * 400, 2),  # exactly 400 words
            ("word " * 401, 3),  # just over 400 words
            ("word " * 450, 3),  # 450 words
            ("word " * 600, 3),  # exactly 600 words
            ("word " * 601, 4),  # just over 600 words
        ]
    )
    def test_various_lengths(self, body, expected):
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == expected

    def test_minimum_duration_for_empty_and_short_inputs(self):
        # Arrange
        cases = ["", " ", "\n", "\t", "   \n\t  "]
        # Act & Assert
        for case in cases:
            assert get_reading_duration(case) == 1

    def test_non_latin_characters(self):
        # Arrange
        chinese_text = "这是一个测试。"  # No spaces, should count as 1 word
        japanese_text = "これはテストです。"  # No spaces, should count as 1 word
        mixed_text = "word 这是一个测试。 word"  # 3 words
        # Act & Assert
        assert get_reading_duration(chinese_text) == 1
        assert get_reading_duration(japanese_text) == 1
        assert get_reading_duration(mixed_text) == 1

    def test_multiple_spaces_between_words(self):
        # Arrange
        body = "word    word\tword\nword"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1  # 4 words

    def test_large_input(self):
        # Arrange
        body = "word " * 10000  # 10,000 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 50  # 10,000 / 200 = 50

    def test_leading_and_trailing_whitespace(self):
        # Arrange
        body = "   word word word   "
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1  # 3 words

    def test_only_newlines_and_tabs(self):
        # Arrange
        body = "\n\n\t\t"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_exactly_on_boundary(self):
        # Arrange
        body = "word " * 200  # exactly 200 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_just_over_boundary(self):
        # Arrange
        body = "word " * 201  # 201 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 2