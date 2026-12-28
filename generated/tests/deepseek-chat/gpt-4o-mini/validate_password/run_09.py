import pytest
from implementation import validate_password

class TestValidatePassword:
    def test_none_password(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_string_password(self):
        result = validate_password("")
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    def test_short_password(self):
        result = validate_password("Short1!")
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    def test_long_password(self):
        long_password = "a" * 73
        result = validate_password(long_password)
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    def test_missing_lowercase(self):
        password = "UPPERCASE123!"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_missing_uppercase(self):
        password = "lowercase123!"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_missing_digit_or_punctuation(self):
        password = "NoDigitsOrPunct"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_multiple_errors(self):
        password = "short"
        result = validate_password(password)
        assert result == (
            "error",
            {
                "password": [
                    "should be between 12 and 72 character(s)",
                    "at least one upper case character",
                    "at least one digit or punctuation character",
                ]
            },
        )

    def test_valid_password(self):
        password = "ValidPassword123!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_non_string_input(self):
        result = validate_password(12345)
        assert result == ("error", {"password": ["must be a string"]})

    def test_min_length_password(self):
        password = "MinLen12!Ab"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_max_length_password(self):
        password = "a" * 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})