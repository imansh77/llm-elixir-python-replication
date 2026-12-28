import pytest
from implementation import validate_password


class TestValidatePassword:
    """Tests for validate_password function."""

    def test_none_password(self):
        """Test that None password returns a blank error."""
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_string_password(self):
        """Test that empty string password returns a blank error."""
        result = validate_password("")
        assert result == ("error", {"password": ["can't be blank"]})

    def test_non_string_password(self):
        """Test that non-string password returns a blank error."""
        result = validate_password(12345)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_too_short_password(self):
        """Test password shorter than 12 characters."""
        result = validate_password("Short1!")
        assert result == (
            "error",
            {"password": [
                "should be at least 12 character(s)",
                "at least one upper case character"
            ]}
        )

    def test_too_long_password(self):
        """Test password longer than 72 characters."""
        long_password = "a" * 73
        result = validate_password(long_password)
        assert result == (
            "error",
            {"password": [
                "should be at least 12 character(s)",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]}
        )

    def test_missing_lowercase(self):
        """Test password missing lowercase character."""
        result = validate_password("UPPERCASE1!")
        assert result == (
            "error",
            {"password": ["at least one lower case character"]}
        )

    def test_missing_uppercase(self):
        """Test password missing uppercase character."""
        result = validate_password("lowercase1!")
        assert result == (
            "error",
            {"password": ["at least one upper case character"]}
        )

    def test_missing_digit_or_punctuation(self):
        """Test password missing digit or punctuation."""
        result = validate_password("NoDigitOrPunc")
        assert result == (
            "error",
            {"password": ["at least one digit or punctuation character"]}
        )

    def test_valid_password(self):
        """Test valid password meets all requirements."""
        password = "ValidPassw0rd!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_multiple_errors(self):
        """Test password with multiple validation errors."""
        result = validate_password("weak")
        assert result == (
            "error",
            {"password": [
                "should be at least 12 character(s)",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]}
        )

    def test_minimum_length_password(self):
        """Test password with exactly 12 characters."""
        password = "ValidPassw0rd"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_maximum_length_password(self):
        """Test password with exactly 72 characters."""
        password = "V" + "a" * 70 + "1!"
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_only_punctuation(self):
        """Test password with only punctuation (but meets other requirements)."""
        password = "PUNCTUATION!"
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["at least one digit or punctuation character"]}
        )