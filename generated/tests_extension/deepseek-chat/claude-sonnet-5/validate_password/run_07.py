import pytest
from implementation import validate_password


class TestValidatePassword:
    """Tests for validate_password function."""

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
        assert result == (
            "error",
            {"password": ["should be at least 12 character(s)"]},
        )

    def test_password_too_long(self):
        long_pwd = "A" * 73 + "a1!"
        result = validate_password(long_pwd)
        assert result == (
            "error",
            {"password": ["should be at least 12 character(s)"]},
        )

    def test_missing_lowercase(self):
        result = validate_password("ALLUPPERCASE1!")
        assert result == (
            "error",
            {"password": ["at least one lower case character"]},
        )

    def test_missing_uppercase(self):
        result = validate_password("alllowercase1!")
        assert result == (
            "error",
            {"password": ["at least one upper case character"]},
        )

    def test_missing_digit_or_punctuation(self):
        result = validate_password("NoDigitsOrPunct")
        assert result == (
            "error",
            {"password": ["at least one digit or punctuation character"]},
        )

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
        pwd = "ValidP@ssw0rd123"
        result = validate_password(pwd)
        assert result == ("ok", {"password": pwd})