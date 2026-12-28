# test_implementation.py

import pytest
from implementation import validate_password

class TestValidatePassword:
    
    def test_missing_password(self):
        """Test case for None password."""
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_string_password(self):
        """Test case for empty string password."""
        result = validate_password("")
        assert result == ("error", {"password": ["can't be blank"]})

    def test_short_password(self):
        """Test case for password shorter than 12 characters."""
        result = validate_password("Short1!")
        assert result == ("error", {"password": ["should be at least 12 character(s)", 
                                                  "at least one upper case character"]})

    def test_long_password(self):
        """Test case for password longer than 72 characters."""
        long_password = "A" * 73
        result = validate_password(long_password)
        assert result == ("error", {"password": ["should be at least 12 character(s)"]})

    def test_no_lowercase(self):
        """Test case for password without lowercase characters."""
        result = validate_password("NOLOWERCASE1!")
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_no_uppercase(self):
        """Test case for password without uppercase characters."""
        result = validate_password("nouppercase1!")
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_no_digit_or_punctuation(self):
        """Test case for password without digit or punctuation."""
        result = validate_password("NoDigitsOrPunctuation")
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_valid_password(self):
        """Test case for a valid password."""
        result = validate_password("Valid1Password!")
        assert result == ("ok", {"password": "Valid1Password!"})

    def test_multiple_errors(self):
        """Test case for password with multiple validation errors."""
        result = validate_password("short")
        assert result == ("error", {"password": [
            "should be at least 12 character(s)",
            "at least one upper case character",
            "at least one digit or punctuation character"
        ]})