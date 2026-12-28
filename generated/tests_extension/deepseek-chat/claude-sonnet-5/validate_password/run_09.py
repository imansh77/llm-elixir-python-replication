import pytest
from implementation import validate_password


class TestValidatePassword:
    """Test cases for validate_password function."""

    def test_none_password(self):
        """Test that None password returns 'can't be blank' error."""
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_string_password(self):
        """Test that empty string password returns 'can't be blank' error."""
        result = validate_password("")
        assert result == ("error", {"password": ["can't be blank"]})

    def test_non_string_password(self):
        """Test that non-string password returns 'can't be blank' error."""
        result = validate_password(12345)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_short_password(self):
        """Test that password shorter than 12 chars returns length error."""
        result = validate_password("Short1!")
        assert result == (
            "error",
            {"password": ["should be at least 12 character(s)"]},
        )

    def test_long_password(self):
        """Test that password longer than 72 chars returns length error."""
        long_pwd = "A" * 73 + "a1!"
        result = validate_password(long_pwd)
        assert result == (
            "error",
            {"password": ["should be at least 12 character(s)"]},
        )

    def test_missing_lowercase(self):
        """Test password missing lowercase returns appropriate error."""
        result = validate_password("UPPERCASE123!")
        assert result == (
            "error",
            {"password": ["at least one lower case character"]},
        )

    def test_missing_uppercase(self):
        """Test password missing uppercase returns appropriate error."""
        result = validate_password("lowercase123!")
        assert result == (
            "error",
            {"password": ["at least one upper case character"]},
        )

    def test_missing_digit_or_punctuation(self):
        """Test password missing digit/punctuation returns appropriate error."""
        result = validate_password("MissingSpecialChars")
        assert result == (
            "error",
            {"password": ["at least one digit or punctuation character"]},
        )

    def test_multiple_errors(self):
        """Test password with multiple issues returns all errors."""
        result = validate_password("short")
        assert result == (
            "error",
            {
                "password": [
                    "should be at least 12 character(s)",
                    "at least one upper case character",
                    "at least one digit or punctuation character",
                ]
            },
        )

    def test_valid_password(self):
        """Test that a valid password returns success."""
        valid_pwd = "ValidP@ssw0rd123"
        result = validate_password(valid_pwd)
        assert result == ("ok", {"password": valid_pwd})

    def test_min_length_password(self):
        """Test that password with exactly 12 chars is valid."""
        min_len_pwd = "A1!bcdefghij"
        result = validate_password(min_len_pwd)
        assert result == ("ok", {"password": min_len_pwd})

    def test_max_length_password(self):
        """Test that password with exactly 72 chars is valid."""
        max_len_pwd = "A1!" + "a" * 69
        result = validate_password(max_len_pwd)
        assert result == ("ok", {"password": max_len_pwd})