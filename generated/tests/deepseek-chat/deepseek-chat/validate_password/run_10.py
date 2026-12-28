import pytest
from implementation import validate_password

class TestValidatePassword:
    def test_none_password(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_string_password(self):
        result = validate_password("")
        assert result == ("error", {"password": ["should be at least 12 character(s) and at most 72 character(s)"]})

    def test_too_short_password(self):
        result = validate_password("Short1!")
        assert result == ("error", {"password": ["should be at least 12 character(s) and at most 72 character(s)"]})

    def test_too_long_password(self):
        long_password = "a" * 73
        result = validate_password(long_password)
        assert result == ("error", {"password": ["should be at least 12 character(s) and at most 72 character(s)"]})

    def test_missing_lowercase(self):
        result = validate_password("UPPERCASE123!")
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_missing_uppercase(self):
        result = validate_password("lowercase123!")
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_missing_digit_or_punctuation(self):
        result = validate_password("NoDigitsOrPunct")
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_multiple_errors(self):
        result = validate_password("short")
        assert result == ("error", {
            "password": [
                "should be at least 12 character(s) and at most 72 character(s)",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]
        })

    def test_valid_password(self):
        password = "ValidPassword123!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_min_length_password(self):
        password = "MinLenPass1!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_max_length_password(self):
        password = "a" * 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})