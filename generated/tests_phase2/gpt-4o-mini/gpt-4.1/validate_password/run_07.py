import pytest
from implementation import validate_password

class TestValidatePassword:

    def test_missing_password(self):
        assert validate_password(None) == ("error", {"password": ["can't be blank"]})
        assert validate_password('') == ("error", {"password": ["can't be blank"]})

    def test_short_password(self):
        assert validate_password("short") == ("error", {"password": ["should be at least 12 character(s)"]})

    def test_long_password(self):
        long_password = "a" * 73
        assert validate_password(long_password) == ("error", {"password": ["should be at most 72 character(s)"]})

    def test_missing_lowercase(self):
        assert validate_password("NOLOWERCASE123!") == ("error", {"password": ["at least one lower case character"]})

    def test_missing_uppercase(self):
        assert validate_password("nouppercase123!") == ("error", {"password": ["at least one upper case character"]})

    def test_missing_digit_or_punctuation(self):
        assert validate_password("NoDigitOrPunctuation") == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_valid_password(self):
        assert validate_password("ValidPassword123!") == ("ok", {"password": "ValidPassword123!"})

    def test_multiple_errors(self):
        assert validate_password("short") == ("error", {"password": [
            "should be at least 12 character(s)",
            "at least one upper case character",
            "at least one digit or punctuation character"
        ]})