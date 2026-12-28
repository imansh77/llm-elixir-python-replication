import pytest
from implementation import validate_password


class TestValidatePassword:
    def test_none_password(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_string_password(self):
        result = validate_password("")
        assert result == ("error", {"password": ["can't be blank"]})

    def test_non_string_password(self):
        result = validate_password(12345)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_password_too_short(self):
        result = validate_password("Short1!")
        assert result == ("error", {"password": ["should be at least 12 character(s)"]})

    def test_password_too_long(self):
        long_password = "a" * 73
        result = validate_password(long_password)
        assert result == ("error", {"password": ["should be at most 72 character(s)"]})

    def test_password_no_lowercase(self):
        password = "UPPERCASE123!"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_password_no_uppercase(self):
        password = "lowercase123!"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_password_no_digit_or_punctuation(self):
        password = "NoDigitsOrPunct"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_password_multiple_errors(self):
        password = "weak"
        result = validate_password(password)
        assert result == (
            "error",
            {
                "password": [
                    "should be at least 12 character(s)",
                    "at least one upper case character",
                    "at least one digit or punctuation character",
                ]
            },
        )

    def test_valid_password(self):
        password = "ValidPassword123!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_valid_password_min_length(self):
        password = "ValidPass123!"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_valid_password_max_length(self):
        password = "A" * 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})