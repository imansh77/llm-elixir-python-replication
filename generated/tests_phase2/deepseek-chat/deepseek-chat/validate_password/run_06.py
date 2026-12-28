import pytest
from implementation import validate_password


class TestValidatePassword:
    def test_none_password(self):
        status, result = validate_password(None)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_empty_string_password(self):
        status, result = validate_password("")
        assert status == "error"
        assert result == {"password": ["should be at least 12 character(s)"]}

    def test_too_short_password(self):
        status, result = validate_password("Short1!")
        assert status == "error"
        assert result == {"password": ["should be at least 12 character(s)"]}

    def test_too_long_password(self):
        long_password = "a" * 73
        status, result = validate_password(long_password)
        assert status == "error"
        assert result == {"password": ["should be at most 72 character(s)"]}

    def test_no_lowercase(self):
        password = "UPPERCASE123!"
        status, result = validate_password(password)
        assert status == "error"
        assert result == {"password": ["at least one lower case character"]}

    def test_no_uppercase(self):
        password = "lowercase123!"
        status, result = validate_password(password)
        assert status == "error"
        assert result == {"password": ["at least one upper case character"]}

    def test_no_digit_or_punctuation(self):
        password = "NoDigitsOrPunct"
        status, result = validate_password(password)
        assert status == "error"
        assert result == {"password": ["at least one digit or punctuation character"]}

    def test_multiple_errors(self):
        password = "short"
        status, result = validate_password(password)
        assert status == "error"
        assert result == {
            "password": [
                "should be at least 12 character(s)",
                "at least one upper case character",
                "at least one digit or punctuation character",
            ]
        }

    def test_valid_password(self):
        password = "ValidPassword123!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_min_length_password(self):
        password = "MinLen12Chars!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_max_length_password(self):
        password = "a" * 72
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_all_character_types(self):
        password = "Abcdefg123!@#"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}