import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    @pytest.mark.parametrize("input_text,expected", [
        # Basic cases
        ("", 1),
        ("   ", 1),
        ("word", 1),
        ("word " * 199, 1),
        ("word " * 200, 1),
        ("word " * 201, 2),
        
        # Edge cases with various whitespace
        ("  hello world  ", 1),
        ("word\tword\nword", 1),
        ("word" + " " * 100 + "word", 1),
        
        # Exact minute boundaries
        ("word " * 400, 2),
        ("word " * 600, 3),
        
        # Long text
        ("word " * 450, 3),
        ("word " * 999, 5),
        
        # Non-ASCII characters
        ("你好 世界", 1),
        ("こんにちは 世界 " * 100, 1),
    ])
    def test_reading_duration(self, input_text, expected):
        assert get_reading_duration(input_text) == expected

    def test_large_input(self):
        """Test that very large input calculates correctly"""
        large_text = "word " * 100000
        assert get_reading_duration(large_text) == 500

    def test_minimum_one_minute(self):
        """Test that empty input returns 1"""
        assert get_reading_duration("") == 1