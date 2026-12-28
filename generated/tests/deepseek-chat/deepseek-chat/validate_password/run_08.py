import pytest
from implementation import validate_password

class TestValidatePassword:
    def test_valid_password(self):
        password = "StrongP@ssw0rd!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_missing_password(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_password(self):
        result = validate_password("")
        assert result == ("error", {"password": ["can't be blank"]})

    def test_password_too_short(self):
        password = "ShortPwd"
        result = validate_password(password)
        assert result == ("error", {"password": ["should be at least 12 character(s)", "at least one upper case character", "at least one digit or punctuation character"]})

    def test_password_too_long(self):
        password = "A" * 73
        result = validate_password(password)
        assert result == ("error", {"password": ["should be at least 12 character(s)"]})

    def test_password_no_lowercase(self):
        password = "STRONGP@SSW0RD!"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_password_no_uppercase(self):
        password = "strongp@ssw0rd!"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_password_no_digit_or_punctuation(self):
        password = "StrongPassword"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_multiple_errors(self):
        password = "weak"
        result = validate_password(password)
        assert result == ("error", {"password": ["should be at least 12 character(s)", "at least one upper case character", "at least one digit or punctuation character"]})

    def test_password_exact_min_length(self):
        password = "A" * 12
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one lower case character", "at least one digit or punctuation character"]})

    def test_password_exact_max_length(self):
        password = "A" * 72
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one lower case character", "at least one digit or punctuation character"]})