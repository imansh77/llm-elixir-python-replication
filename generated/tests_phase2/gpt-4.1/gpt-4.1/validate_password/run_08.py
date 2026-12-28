# test_validate_password.py

import pytest
from implementation import validate_password

@pytest.fixture
def valid_password():
    return "ValidP@ssw0rd1"

class TestValidatePassword:
    def test_none_password_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_string_password_returns_blank_error(self):
        result = validate_password("")
        assert result == ("error", {"password": ["can't be blank"]})

    def test_whitespace_only_password_returns_blank_error(self):
        result = validate_password("    ")
        assert result == ("error", {"password": ["can't be blank"]})

    def test_password_too_short(self):
        password = "Short1A!"
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

    def test_password_too_long(self):
        password = "A" * 73 + "a1!"
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be at most 72 character(s)" in result[1]["password"]

    def test_password_missing_lowercase(self):
        password = "PASSWORD123!@#"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]

    def test_password_missing_uppercase(self):
        password = "password123!@#"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one upper case character" in result[1]["password"]

    def test_password_missing_digit_and_punctuation(self):
        password = "PasswordOnly"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one digit or punctuation character" in result[1]["password"]

    def test_password_missing_digit_but_has_punctuation(self):
        password = "PasswordOnly!"
        result = validate_password(password)
        assert result[0] == "ok"
        assert result[1] == {"password": password}

    def test_password_missing_punctuation_but_has_digit(self):
        password = "PasswordOnly1"
        result = validate_password(password)
        assert result[0] == "ok"
        assert result[1] == {"password": password}

    def test_password_with_all_requirements(self, valid_password):
        result = validate_password(valid_password)
        assert result == ("ok", {"password": valid_password})

    def test_password_with_multiple_failures(self):
        password = "short"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_password_with_all_errors(self):
        password = ""
        result = validate_password(password)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_password_with_exactly_12_characters(self):
        password = "Abcdefg123!@"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_exactly_72_characters(self):
        # 70 chars + 1 uppercase + 1 digit
        password = "a" * 70 + "A1"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_just_over_72_characters(self):
        password = "a" * 71 + "A1b"
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be at most 72 character(s)" in result[1]["password"]

    def test_password_with_non_ascii_characters(self):
        password = "Abcdefghijk1!"  # valid, now add a unicode char
        password = password[:-1] + "ü"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_only_digits_and_punctuation(self):
        password = "1234567890!@#A"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]

    def test_password_with_only_upper_and_lower(self):
        password = "Abcdefghijklmnop"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one digit or punctuation character" in result[1]["password"]

    def test_password_with_only_upper_and_digit(self):
        password = "ABCDEFGHIJKL1"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]

    def test_password_with_only_lower_and_digit(self):
        password = "abcdefghijkl1"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one upper case character" in result[1]["password"]

    def test_password_with_only_lower_and_punctuation(self):
        password = "abcdefghijk!"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one upper case character" in result[1]["password"]

    def test_password_with_only_upper_and_punctuation(self):
        password = "ABCDEFGHIJK!"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]

    def test_password_with_spaces_inside(self):
        password = "Valid Passw0rd!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_leading_and_trailing_spaces(self):
        password = "   ValidP@ssw0rd1   "
        result = validate_password(password)
        # Spaces are counted in length and content
        assert result == ("ok", {"password": password})

    def test_password_is_not_string_type(self):
        result = validate_password(123456789012)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_password_with_underscore_as_punctuation(self):
        password = "ValidPassword_"
        # Needs at least one digit or punctuation, underscore is allowed
        # But also needs at least one digit or punctuation, so this is valid
        # if it has uppercase, lowercase, and underscore
        assert any(c == "_" for c in password)
        assert any(c.isupper() for c in password)
        assert any(c.islower() for c in password)
        result = validate_password(password)
        assert result == ("ok", {"password": password})