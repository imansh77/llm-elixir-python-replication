# test_get_reading_duration.py

import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    @pytest.mark.parametrize(
        "body,expected",
        [
            ("", 1),  # Empty string
            ("    ", 1),  # Only whitespace
            ("\n\t  \n", 1),  # Whitespace with newlines/tabs
            ("word", 1),  # Single word
            ("word " * 1, 1),  # One word with trailing space
            ("word " * 199, 1),  # 199 words, just under 200
            ("word " * 200, 1),  # Exactly 200 words
            ("word " * 201, 2),  # 201 words, just over 200
            ("word " * 399, 2),  # 399 words, just under 400
            ("word " * 400, 2),  # Exactly 400 words
            ("word " * 401, 3),  # 401 words, just over 400
            ("word " * 450, 3),  # Example from spec
            ("This is a simple blog post with about fifty words total " * 1, 1),  # Example from spec
        ]
    )
    def test_basic_cases(self, body, expected):
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == expected

    def test_minimum_duration_for_empty_and_short_inputs(self):
        # Arrange
        bodies = ["", " ", "\n", "\t", "   \n\t  "]
        # Act & Assert
        for body in bodies:
            assert get_reading_duration(body) == 1

    def test_non_latin_characters(self):
        # Arrange
        chinese_text = "这是一个测试。"  # No spaces, should count as 1 word
        japanese_text = "これはテストです。"  # No spaces, should count as 1 word
        mixed_text = "word 这是一个测试。 word"  # 3 words
        # Act & Assert
        assert get_reading_duration(chinese_text) == 1
        assert get_reading_duration(japanese_text) == 1
        assert get_reading_duration(mixed_text) == 1

    def test_multiple_spaces_and_newlines(self):
        # Arrange
        body = "word   word\nword\tword    word"
        # 5 words, lots of whitespace
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_large_input(self):
        # Arrange
        body = "word " * 10000  # 10,000 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 50  # 10,000 / 200 = 50

    def test_exactly_on_minute_boundaries(self):
        # Arrange
        for n_words, expected in [(200, 1), (400, 2), (600, 3), (800, 4)]:
            body = "word " * n_words
            # Act
            result = get_reading_duration(body)
            # Assert
            assert result == expected

    def test_just_over_minute_boundaries(self):
        # Arrange
        for n_words, expected in [(201, 2), (401, 3), (601, 4), (801, 5)]:
            body = "word " * n_words
            # Act
            result = get_reading_duration(body)
            # Assert
            assert result == expected

    def test_long_word_and_punctuation(self):
        # Arrange
        body = "supercalifragilisticexpialidocious! " * 200
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_mixed_content(self):
        # Arrange
        body = "Hello, world! 1234\n\n\tThis\tis a test.\n\nword " * 40  # 320 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 2