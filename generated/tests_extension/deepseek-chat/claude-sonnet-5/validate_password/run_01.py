import pytest
from implementation import validate_password


class TestValidatePassword:
    """Test suite for validate_password function."""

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

    def test_too_short_password(self):
        """Test that password shorter than 12 chars returns length error."""
        result = validate_password("Short1!")
        assert result == ("error", {"password": ["should be at least 12 character(s)"]})

    def test_too_long_password(self):
        """Test that password longer than 72 chars returns length error."""
        long_pw = "A" * 73 + "a1!"
        result = validate_password(long_pw)
        assert result == ("error", {"password": ["should be at least 12 character(s)"]})

    def test_missing_lowercase(self):
        """Test password missing lowercase returns appropriate error."""
        result = validate_password("ALLUPPERCASE1!")
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_missing_uppercase(self):
        """Test password missing uppercase returns appropriate error."""
        result = validate_password("alllowercase1!")
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_missing_digit_or_punct(self):
        """Test password missing digit/punctuation returns appropriate error."""
        result = validate_password("NoDigitsOrPunct")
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
        """Test that valid password returns success."""
        valid_pw = "ValidPassword1!"
        result = validate_password(valid_pw)
        assert result == ("ok", {"password": valid_pw})

    def test_edge_case_min_length(self):
        """Test password with exactly 12 characters is valid."""
        valid_pw = "A" * 11 + "a1!"
        result = validate_password(valid_pw)
        assert result[0] == "ok"

    def test_edge_case_max_length(self):
        """Test password with exactly 72 characters is valid."""
        valid_pw = "A" * 69 + "a1!"
        result = validate_password(valid_pw)
        assert result[0] == "ok"