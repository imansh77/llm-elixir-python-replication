import pytest
from implementation import validate_password

class TestValidatePassword:
    def test_none_password(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_password(self):
        result = validate_password("")
        assert result == ("error", {"password": ["should be at least 12 character(s) and at most 72"]})

    def test_short_password(self):
        result = validate_password("Short1!")
        assert result == ("error", {"password": ["should be at least 12 character(s) and at most 72"]})

    def test_long_password(self):
        result = validate_password("a" * 73)
        assert result == ("error", {"password": ["should be at least 12 character(s) and at most 72"]})

    def test_missing_lowercase(self):
        result = validate_password("UPPERCASE1!")
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_missing_uppercase(self):
        result = validate_password("lowercase1!")
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_missing_digit_or_punctuation(self):
        result = validate_password("LowercaseUppercase")
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_multiple_errors(self):
        result = validate_password("Short")
        assert result == ("error", {
            "password": [
                "should be at least 12 character(s) and at most 72",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]
        })

    def test_valid_password(self):
        password = "StrongP@ssw0rd!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_valid_password_with_min_length(self):
        password = "ValidPass1!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_valid_password_with_max_length(self):
        password = "a" * 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})