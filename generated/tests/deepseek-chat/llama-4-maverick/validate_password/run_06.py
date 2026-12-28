import pytest
from implementation import validate_password

class TestValidatePassword:
    def test_none_password(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_password(self):
        result = validate_password("")
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    def test_short_password(self):
        result = validate_password("Short1!")
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    def test_long_password(self):
        long_password = "A" * 73 + "a1!"
        result = validate_password(long_password)
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    def test_missing_lowercase(self):
        result = validate_password("UPPERCASE123!")
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_missing_uppercase(self):
        result = validate_password("lowercase123!")
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_missing_digit_or_punctuation(self):
        result = validate_password("MissingSpecialChar")
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_multiple_errors(self):
        result = validate_password("short")
        assert result == ("error", {
            "password": [
                "should be between 12 and 72 character(s)",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]
        })

    def test_valid_password(self):
        password = "ValidPassword123!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_valid_password_with_min_length(self):
        password = "Exactly12!!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_valid_password_with_max_length(self):
        password = "A" * 70 + "a1!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_valid_password_with_only_punctuation(self):
        password = "PasswordWITH@"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_valid_password_with_only_digit(self):
        password = "PasswordWITH1"
        result = validate_password(password)
        assert result == ("ok", {"password": password})