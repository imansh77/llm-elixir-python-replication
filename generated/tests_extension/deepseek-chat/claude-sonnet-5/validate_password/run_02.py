import pytest
from implementation import validate_password


class TestValidatePassword:
    """Test cases for validate_password function."""

    def test_none_password(self):
        """Test that None password returns error."""
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_string_password(self):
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
        """Test that password missing lowercase returns error."""
        result = validate_password("UPPERCASE123!")
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_missing_uppercase(self):
        """Test that password missing uppercase returns error."""
        result = validate_password("lowercase123!")
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_missing_digit_or_punctuation(self):
        """Test that password missing digit/punctuation returns error."""
        result = validate_password("MissingSpecialChars")
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_multiple_errors(self):
        """Test that password with multiple issues returns all errors."""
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
        """Test that valid password returns success."""
        valid_pw = "ValidPassword123!"
        result = validate_password(valid_pw)
        assert result == ("ok", {"password": valid_pw})

    def test_min_length_password(self):
        """Test that password with exactly 12 chars is valid."""
        min_pw = "aA1!56789012"
        result = validate_password(min_pw)
        assert result == ("ok", {"password": min_pw})

    def test_max_length_password(self):
        """Test that password with exactly 72 chars is valid."""
        max_pw = "A" * 70 + "a1!"
        result = validate_password(max_pw)
        assert result == ("ok", {"password": max_pw})

    def test_valid_with_all_special_chars(self):
        """Test that password with all allowed special chars is valid."""
        special_pw = "A!?@#$%^&*_0a"
        result = validate_password(special_pw)
        assert result == ("ok", {"password": special_pw})