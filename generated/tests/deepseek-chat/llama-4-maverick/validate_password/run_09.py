import pytest
from implementation import validate_password

class TestValidatePassword:
    def test_password_none(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_password_not_string(self):
        result = validate_password(12345)
        assert result == ("error", {"password": ["must be a string"]})

    def test_password_too_short(self):
        result = validate_password("Short1!")
        assert result == ("error", {"password": ["should be at least 12 character(s)"]})

    def test_password_too_long(self):
        long_password = "a" * 73
        result = validate_password(long_password)
        assert result == ("error", {"password": ["should be at most 72 character(s)"]})

    def test_password_no_lowercase(self):
        result = validate_password("ALLUPPERCASE1!")
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_password_no_uppercase(self):
        result = validate_password("alllowercase1!")
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_password_no_digit_or_punctuation(self):
        result = validate_password("NoDigitsOrPunct")
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_password_multiple_errors(self):
        result = validate_password("weak")
        assert result == ("error", {
            "password": [
                "should be at least 12 character(s)",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]
        })

    def test_password_valid(self):
        password = "StrongP@ssw0rd!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_valid_min_length(self):
        password = "ValidPass1!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_valid_max_length(self):
        password = "a" * 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})