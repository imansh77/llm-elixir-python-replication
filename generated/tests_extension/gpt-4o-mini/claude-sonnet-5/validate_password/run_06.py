# test_validate_password.py

import pytest
from implementation import validate_password

class TestValidatePassword:

    def test_missing_password(self):
        """Test when password is None."""
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_password(self):
        """Test when password is an empty string."""
        result = validate_password("")
        assert result == ("error", {"password": ["can't be blank"]})

    def test_non_string_password(self):
        """Test when password is not a string."""
        result = validate_password(12345)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_short_password(self):
        """Test when password is shorter than 12 characters."""
        result = validate_password("Short1!")
        assert result == ("error", {"password": ["should be at least 12 character(s)", 
                                                  "at least one upper case character"]})

    def test_long_password(self):
        """Test when password is longer than 72 characters."""
        long_password = "A" * 73 + "1!"
        result = validate_password(long_password)
        assert result == ("error", {"password": ["should be at least 12 character(s)"]})

    def test_missing_lowercase(self):
        """Test when password lacks a lowercase character."""
        result = validate_password("ALLUPPERCASE1!")
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_missing_uppercase(self):
        """Test when password lacks an uppercase character."""
        result = validate_password("alllowercase1!")
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_missing_digit_or_punctuation(self):
        """Test when password lacks a digit or punctuation character."""
        result = validate_password("NoDigitsOrPunctuation")
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_valid_password(self):
        """Test when password meets all requirements."""
        result = validate_password("Valid1Password!")
        assert result == ("ok", {"password": "Valid1Password!"})

    def test_multiple_errors(self):
        """Test when password has multiple validation errors."""
        result = validate_password("short")
        assert result == ("error", {"password": [
            "should be at least 12 character(s)",
            "at least one upper case character",
            "at least one digit or punctuation character"
        ]})