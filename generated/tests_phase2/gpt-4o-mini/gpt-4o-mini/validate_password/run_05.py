import pytest
from implementation import validate_password

class TestValidatePassword:

    def test_missing_password(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_string_password(self):
        result = validate_password("")
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    def test_short_password(self):
        result = validate_password("short")
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)", 
                                                  "at least one upper case character", 
                                                  "at least one digit or punctuation character"]})

    def test_long_password(self):
        result = validate_password("A" * 73)
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    def test_password_without_lowercase(self):
        result = validate_password("NOLOWERCASE123!")
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_password_without_uppercase(self):
        result = validate_password("nouppercase123!")
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_password_without_digit_or_punctuation(self):
        result = validate_password("NoDigitOrPunctuation")
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_valid_password(self):
        result = validate_password("ValidP@ssw0rd!")
        assert result == ("ok", {"password": "ValidP@ssw0rd!"})

    def test_password_with_multiple_errors(self):
        result = validate_password("short")
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)", 
                                                  "at least one upper case character", 
                                                  "at least one digit or punctuation character"]})

    def test_password_with_all_requirements_met(self):
        result = validate_password("StrongP@ssw0rd!")
        assert result == ("ok", {"password": "StrongP@ssw0rd!"})