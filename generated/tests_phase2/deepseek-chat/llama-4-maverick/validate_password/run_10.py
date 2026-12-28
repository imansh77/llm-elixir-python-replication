import pytest
from implementation import validate_password

class TestValidatePassword:
    def test_none_password(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_password(self):
        result = validate_password("")
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)", "at least one lower case character", "at least one upper case character", "at least one digit or punctuation character"]})

    def test_short_password(self):
        result = validate_password("Short1!")
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    def test_long_password(self):
        result = validate_password("a" * 73)
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    def test_missing_lowercase(self):
        result = validate_password("PASSWORD123!")
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_missing_uppercase(self):
        result = validate_password("password123!")
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_missing_digit_or_punctuation(self):
        result = validate_password("Password")
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_multiple_errors(self):
        result = validate_password("weak")
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)", "at least one upper case character", "at least one digit or punctuation character"]})

    def test_valid_password(self):
        password = "StrongP@ssw0rd!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_valid_password_with_min_length(self):
        password = "ValidPass123!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_valid_password_with_max_length(self):
        password = "A" * 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})