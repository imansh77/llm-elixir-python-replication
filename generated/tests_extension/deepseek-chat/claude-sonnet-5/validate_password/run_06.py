import pytest
from implementation import validate_password


class TestValidatePassword:
    """Test cases for validate_password function."""

    def test_none_password(self):
        """Test that None password returns error."""
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_password(self):
        """Test that empty string password returns error."""
        result = validate_password("")
        assert result == ("error", {"password": ["can't be blank"]})

    def test_non_string_password(self):
        """Test that non-string password returns error."""
        result = validate_password(12345)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_short_password(self):
        """Test that password shorter than 12 chars returns error."""
        result = validate_password("Short1!")
        assert result == ("error", {"password": ["should be at least 12 character(s)"]})

    def test_long_password(self):
        """Test that password longer than 72 chars returns error."""
        long_pw = "A" * 73 + "a1!"
        result = validate_password(long_pw)
        assert result == ("error", {"password": ["should be at least 12 character(s)"]})

    def test_missing_lowercase(self):
        """Test password missing lowercase returns error."""
        result = validate_password("UPPER1234!@#")
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_missing_uppercase(self):
        """Test password missing uppercase returns error."""
        result = validate_password("lower1234!@#")
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_missing_digit_or_punct(self):
        """Test password missing digit/punctuation returns error."""
        result = validate_password("LowerUpper")
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_multiple_errors(self):
        """Test password with multiple issues returns all errors."""
        result = validate_password("short")
        expected_errors = [
            "should be at least 12 character(s)",
            "at least one upper case character",
            "at least one digit or punctuation character"
        ]
        assert result == ("error", {"password": expected_errors})

    def test_valid_password(self):
        """Test valid password returns success."""
        valid_pw = "ValidPassword123!"
        result = validate_password(valid_pw)
        assert result == ("ok", {"password": valid_pw})

    def test_min_length_password(self):
        """Test password with exactly 12 chars is valid."""
        min_len_pw = "A1!bcdefghij"
        result = validate_password(min_len_pw)
        assert result == ("ok", {"password": min_len_pw})

    def test_max_length_password(self):
        """Test password with exactly 72 chars is valid."""
        max_len_pw = "A1!" + "a" * 69
        result = validate_password(max_len_pw)
        assert result == ("ok", {"password": max_len_pw})