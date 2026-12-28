import pytest
from implementation import validate_password

class TestValidatePassword:
    def test_none_password(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_string_password(self):
        result = validate_password("")
        assert result == (
            "error",
            {"password": [
                "should be between 12 and 72 character(s)",
                "at least one lower case character",
                "at least one upper case character",
                "at least one digit or punctuation character",
            ]}
        )

    def test_short_password(self):
        result = validate_password("Short1!")
        assert result == (
            "error",
            {"password": [
                "should be between 12 and 72 character(s)",
                "at least one lower case character",
            ]}
        )

    def test_long_password(self):
        long_password = "a" * 73 + "A1!"
        result = validate_password(long_password)
        assert result == (
            "error",
            {"password": [
                "should be between 12 and 72 character(s)",
            ]}
        )

    def test_no_lowercase_password(self):
        result = validate_password("UPPERCASE123!")
        assert result == (
            "error",
            {"password": [
                "at least one lower case character",
            ]}
        )

    def test_no_uppercase_password(self):
        result = validate_password("lowercase123!")
        assert result == (
            "error",
            {"password": [
                "at least one upper case character",
            ]}
        )

    def test_no_digit_or_punctuation_password(self):
        result = validate_password("NoDigitsOrPunct")
        assert result == (
            "error",
            {"password": [
                "at least one digit or punctuation character",
            ]}
        )

    def test_valid_password(self):
        password = "ValidPassword123!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_multiple_errors(self):
        result = validate_password("short")
        assert result == (
            "error",
            {"password": [
                "should be between 12 and 72 character(s)",
                "at least one lower case character",
                "at least one upper case character",
                "at least one digit or punctuation character",
            ]}
        )

    def test_password_with_non_string_input(self):
        result = validate_password(12345)
        assert result == (
            "error",
            {"password": ["must be a string"]}
        )

    def test_password_with_min_length(self):
        password = "MinLength123!"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_max_length(self):
        password = "a" * 69 + "A1!"  # 72 characters
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})