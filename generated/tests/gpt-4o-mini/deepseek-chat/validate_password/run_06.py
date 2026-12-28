import pytest
from implementation import validate_password

class TestValidatePassword:
    
    def test_missing_password(self):
        """Test when password is None."""
        status, result = validate_password(None)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_empty_password(self):
        """Test when password is an empty string."""
        status, result = validate_password("")
        assert status == "error"
        assert result == {"password": ["should be at least 12 character(s)"]}

    def test_short_password(self):
        """Test when password is shorter than 12 characters."""
        status, result = validate_password("Short1!")
        assert status == "error"
        assert result == {"password": ["should be at least 12 character(s)", "at least one upper case character"]}

    def test_long_password(self):
        """Test when password is longer than 72 characters."""
        long_password = "A" * 73 + "1!"
        status, result = validate_password(long_password)
        assert status == "error"
        assert result == {"password": ["should be at most 72 character(s)"]}

    def test_missing_lowercase(self):
        """Test when password lacks a lowercase character."""
        status, result = validate_password("NOLOWERCASE1!")
        assert status == "error"
        assert result == {"password": ["at least one lower case character"]}

    def test_missing_uppercase(self):
        """Test when password lacks an uppercase character."""
        status, result = validate_password("nouppercase1!")
        assert status == "error"
        assert result == {"password": ["at least one upper case character"]}

    def test_missing_digit_or_punctuation(self):
        """Test when password lacks a digit or punctuation character."""
        status, result = validate_password("NoDigitOrPunctuation")
        assert status == "error"
        assert result == {"password": ["at least one digit or punctuation character"]}

    def test_valid_password(self):
        """Test when password meets all requirements."""
        status, result = validate_password("Valid1Password!")
        assert status == "ok"
        assert result == {"password": "Valid1Password!"}

    def test_multiple_errors(self):
        """Test when password has multiple validation errors."""
        status, result = validate_password("short")
        assert status == "error"
        assert result == {
            "password": [
                "should be at least 12 character(s)",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]
        }