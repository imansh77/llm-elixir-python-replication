import pytest
from implementation import validate_password

class TestValidatePassword:
    def test_none_password(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_non_string_password(self):
        result = validate_password(12345)
        assert result == ("error", {"password": ["must be a string"]})

    def test_short_password(self):
        result = validate_password("Short1!")
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    def test_long_password(self):
        long_pwd = "A" * 73 + "a1!"
        result = validate_password(long_pwd)
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    def test_missing_lowercase(self):
        result = validate_password("UPPERCASE123!")
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_missing_uppercase(self):
        result = validate_password("lowercase123!")
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_missing_digit_or_punctuation(self):
        result = validate_password("MissingSpecialChars")
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_multiple_errors(self):
        result = validate_password("short")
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
        pwd = "ValidP@ssw0rd123"
        result = validate_password(pwd)
        assert result == ("ok", {"password": pwd})

    def test_valid_password_with_punctuation(self):
        pwd = "Another_Valid1!"
        result = validate_password(pwd)
        assert result == ("ok", {"password": pwd})

    def test_valid_password_max_length(self):
        pwd = "A" * 72
        result = validate_password(pwd)
        assert result == ("error", {"password": ["at least one lower case character", "at least one digit or punctuation character"]})

    def test_valid_password_min_length(self):
        pwd = "aA1!aA1!aA1!"
        result = validate_password(pwd)
        assert result == ("ok", {"password": pwd})