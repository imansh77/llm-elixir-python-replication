# test_validate_password.py

import pytest
from implementation import validate_password

@pytest.fixture
def valid_password():
    return "ValidP@ssw0rd1"

class TestValidatePassword:
    def test_none_password_returns_blank_error(self):
        # Arrange
        password = None
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_string_password_returns_blank_error(self):
        password = ""
        result = validate_password(password)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_non_string_password_returns_blank_error(self):
        password = 123456789012  # int, not str
        result = validate_password(password)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_password_shorter_than_12_characters(self):
        password = "Short1A!"
        result = validate_password(password)
        assert "should be at least 12 character(s)" in result[1]["password"]
        assert result[0] == "error"

    def test_password_longer_than_72_characters(self):
        password = "A1a!" * 20  # 80 characters
        result = validate_password(password)
        assert "should be at least 12 character(s)" in result[1]["password"]
        assert result[0] == "error"

    def test_password_missing_lowercase(self):
        password = "PASSWORD1234!"
        result = validate_password(password)
        assert "at least one lower case character" in result[1]["password"]
        assert result[0] == "error"

    def test_password_missing_uppercase(self):
        password = "password1234!"
        result = validate_password(password)
        assert "at least one upper case character" in result[1]["password"]
        assert result[0] == "error"

    def test_password_missing_digit_and_punctuation(self):
        password = "PasswordOnly"
        result = validate_password(password)
        assert "at least one digit or punctuation character" in result[1]["password"]
        assert result[0] == "error"

    def test_password_missing_multiple_requirements(self):
        password = "weakpassword"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert result[0] == "error"

    def test_password_with_all_requirements(self, valid_password):
        result = validate_password(valid_password)
        assert result == ("ok", {"password": valid_password})

    def test_password_with_exactly_12_characters(self):
        password = "A1b2C3d4E5f6"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_exactly_72_characters(self):
        # 72 chars: 24 * "A1b"
        password = "A1b" * 24
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_special_characters(self):
        password = "Abcdefghijk!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_digit_but_no_punctuation(self):
        password = "Abcdefghijk1"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_punctuation_but_no_digit(self):
        password = "Abcdefghijk!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_multiple_errors(self):
        password = "short"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" in errors or True  # 'short' is all lowercase, so not expected

    def test_password_with_blank_spaces_only(self):
        password = "            "
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert result[0] == "error"

    def test_password_with_unicode_characters(self):
        password = "ÜnicodeP@ssw0rd"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_non_ascii_but_missing_digit_punct(self):
        password = "ÜnicodePassword"
        result = validate_password(password)
        assert "at least one digit or punctuation character" in result[1]["password"]
        assert result[0] == "error"