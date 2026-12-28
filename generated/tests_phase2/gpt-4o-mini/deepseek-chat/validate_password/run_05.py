import pytest
from implementation import validate_password

class TestValidatePassword:

    def test_missing_password(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_string_password(self):
        result = validate_password("")
        assert result == ("error", {"password": ["should be at least 12 character(s) and at most 72 character(s)"]})

    def test_short_password(self):
        result = validate_password("short")
        assert result == ("error", {"password": ["should be at least 12 character(s) and at most 72 character(s)"]})

    def test_long_password(self):
        result = validate_password("a" * 73)
        assert result == ("error", {"password": ["should be at least 12 character(s) and at most 72 character(s)"]})

    def test_no_lowercase(self):
        result = validate_password("NOLOWERCASE1!")
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_no_uppercase(self):
        result = validate_password("nouppercase1!")
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_no_digit_or_punctuation(self):
        result = validate_password("NoDigitsOrPunctuation")
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_multiple_errors(self):
        result = validate_password("weakpassword")
        assert result == ("error", {
            "password": [
                "should be at least 12 character(s) and at most 72 character(s)",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]
        })

    def test_strong_password(self):
        result = validate_password("StrongP@ssw0rd!")
        assert result == ("ok", {"password": "StrongP@ssw0rd!"})

    def test_password_with_only_digits(self):
        result = validate_password("123456789012")
        assert result == ("error", {"password": ["at least one lower case character", "at least one upper case character"]})

    def test_password_with_only_uppercase(self):
        result = validate_password("ALLUPPERCASE123!")
        assert result == ("error", {"password": ["at least one lower case character"]})