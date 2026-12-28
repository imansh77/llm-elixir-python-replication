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
        long_pwd = "A" * 73 + "a1!"
        result = validate_password(long_pwd)
        assert result == ("error", {"password": ["should be at least 12 character(s) and at most 72 character(s)"]})

    def test_no_lowercase(self):
        pwd = "UPPERCASE123!"
        result = validate_password(pwd)
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_no_uppercase(self):
        pwd = "lowercase123!"
        result = validate_password(pwd)
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_no_digit_or_punctuation(self):
        pwd = "NoSpecialChars"
        result = validate_password(pwd)
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_multiple_errors(self):
        pwd = "short"
        result = validate_password(pwd)
        assert result == (
            "error",
            {
                "password": [
                    "should be at least 12 character(s) and at most 72 character(s)",
                    "at least one upper case character",
                    "at least one digit or punctuation character",
                ]
            },
        )

    def test_valid_password(self):
        pwd = "ValidPassw0rd!"
        result = validate_password(pwd)
        assert result == ("ok", {"password": pwd})

    def test_edge_case_min_length(self):
        pwd = "Exactly12!!"
        result = validate_password(pwd)
        assert result == ("ok", {"password": pwd})

    def test_edge_case_max_length(self):
        pwd = "A" * 70 + "a1!"
        result = validate_password(pwd)
        assert result == ("ok", {"password": pwd})