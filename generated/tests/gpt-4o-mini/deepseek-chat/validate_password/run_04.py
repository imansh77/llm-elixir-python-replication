import pytest
from implementation import validate_password

class TestValidatePassword:

    def test_missing_password(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_non_string_password(self):
        result = validate_password(12345)
        assert result == ("error", {"password": ["must be a string"]})

    def test_short_password(self):
        result = validate_password("short")
        assert result == ("error", {"password": ["should be at least 12 character(s)"]})

    def test_long_password(self):
        result = validate_password("a" * 73)
        assert result == ("error", {"password": ["should be at most 72 character(s)"]})

    def test_missing_lowercase(self):
        result = validate_password("NOLOWERCASE1!")
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_missing_uppercase(self):
        result = validate_password("nouppercase1!")
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_missing_digit_or_punctuation(self):
        result = validate_password("NoDigitOrPunctuation")
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_multiple_validation_failures(self):
        result = validate_password("short")
        assert result == ("error", {"password": ["should be at least 12 character(s)", 
                                                  "at least one upper case character", 
                                                  "at least one digit or punctuation character"]})

    def test_valid_password(self):
        result = validate_password("StrongP@ssw0rd!")
        assert result == ("ok", {"password": "StrongP@ssw0rd!"})

    def test_valid_password_with_exact_length(self):
        result = validate_password("Valid1Password!")
        assert result == ("ok", {"password": "Valid1Password!"})

    def test_valid_password_with_max_length(self):
        result = validate_password("A" * 72 + "1!")
        assert result == ("ok", {"password": "A" * 72 + "1!"})