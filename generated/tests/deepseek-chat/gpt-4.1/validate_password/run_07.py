import pytest
from implementation import validate_password

class TestValidatePassword:
    def test_none_password(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_password(self):
        result = validate_password("")
        assert result == ("error", {"password": ["can't be blank"]})

    def test_non_string_password(self):
        result = validate_password(12345)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_short_password(self):
        result = validate_password("Short1!")
        assert result == ("error", {"password": ["should be at least 12 character(s)"]})

    def test_long_password(self):
        long_password = "a" * 73
        result = validate_password(long_password)
        assert result == ("error", {"password": ["should be at most 72 character(s)"]})

    def test_no_lowercase(self):
        result = validate_password("UPPERCASE123!")
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_no_uppercase(self):
        result = validate_password("lowercase123!")
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_no_digit_or_punctuation(self):
        result = validate_password("NoDigitsOrPunct")
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_multiple_errors(self):
        result = validate_password("short")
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

    def test_valid_password_with_punctuation(self):
        password = "AnotherValidP@ssw0rd"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_valid_password_max_length(self):
        password = "a" * 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_valid_password_min_length(self):
        password = "aA1!bcdefghij"
        result = validate_password(password)
        assert result == ("ok", {"password": password})