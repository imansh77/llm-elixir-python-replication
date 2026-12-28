# test_validate_password.py

import pytest
from implementation import validate_password

class TestValidatePassword:

    def test_missing_password(self):
        """Test validation with None as password."""
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_password(self):
        """Test validation with an empty string as password."""
        result = validate_password("")
        assert result == ("error", {"password": ["can't be blank"]})

    def test_short_password(self):
        """Test validation with a password shorter than 12 characters."""
        result = validate_password("Short1!")
        assert result == ("error", {"password": ["should be at least 12 character(s)", 
                                                  "at least one lower case character", 
                                                  "at least one upper case character"]})

    def test_long_password(self):
        """Test validation with a password longer than 72 characters."""
        long_password = "A" * 73
        result = validate_password(long_password)
        assert result == ("error", {"password": ["should be at least 12 character(s)"]})

    def test_missing_lowercase(self):
        """Test validation with a password missing a lowercase character."""
        result = validate_password("NOLOWERCASE1!")
        assert result == ("error", {"password": ["at least one lower case character", 
                                                  "at least one digit or punctuation character"]})

    def test_missing_uppercase(self):
        """Test validation with a password missing an uppercase character."""
        result = validate_password("nouppercase1!")
        assert result == ("error", {"password": ["at least one upper case character", 
                                                  "at least one digit or punctuation character"]})

    def test_missing_digit_or_punctuation(self):
        """Test validation with a password missing a digit or punctuation character."""
        result = validate_password("NoDigitOrPunctuation")
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_valid_password(self):
        """Test validation with a strong password."""
        result = validate_password("StrongP@ssw0rd!")
        assert result == ("ok", {"password": "StrongP@ssw0rd!"})

    def test_multiple_errors(self):
        """Test validation with a password that has multiple errors."""
        result = validate_password("weakpassword")
        assert result == ("error", {"password": ["should be at least 12 character(s)", 
                                                  "at least one upper case character", 
                                                  "at least one digit or punctuation character"]})