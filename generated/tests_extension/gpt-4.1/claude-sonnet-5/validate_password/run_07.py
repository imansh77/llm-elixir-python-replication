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

    def test_non_string_password_returns_blank_error(self):
        result = validate_password(123456789012)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_password_too_short_returns_length_error(self):
        result = validate_password("Short1A!")
        assert result == (
            "error",
            {
                "password": [
                    "should be at least 12 character(s)"
                ]
            }
        )

    def test_password_too_long_returns_length_error(self):
        long_pw = "A" * 73 + "a1!"
        result = validate_password(long_pw)
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

    def test_password_missing_lowercase(self):
        pw = "PASSWORD1234!"
        result = validate_password(pw)
        assert result == (
            "error",
            {
                "password": [
                    "at least one lower case character"
                ]
            }
        )

    def test_password_missing_uppercase(self):
        pw = "password1234!"
        result = validate_password(pw)
        assert result == (
            "error",
            {
                "password": [
                    "at least one upper case character"
                ]
            }
        )

    def test_password_missing_digit_and_punctuation(self):
        pw = "PasswordOnly"
        result = validate_password(pw)
        assert result == (
            "error",
            {
                "password": [
                    "at least one digit or punctuation character"
                ]
            }
        )

    def test_password_missing_multiple_requirements(self):
        pw = "weakpassword"
        result = validate_password(pw)
        assert result == (
            "error",
            {
                "password": [
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            }
        )

    def test_password_all_requirements_met(self, valid_password):
        result = validate_password(valid_password)
        assert result == ("ok", {"password": valid_password})

    def test_password_with_minimum_length_and_all_requirements(self):
        pw = "A1a!A1a!A1a!"
        assert len(pw) == 12
        result = validate_password(pw)
        assert result == ("ok", {"password": pw})

    def test_password_with_maximum_length_and_all_requirements(self):
        pw = "A" * 35 + "a" * 35 + "1!"
        pw = pw[:72]  # Ensure exactly 72 chars
        assert len(pw) == 72
        # Ensure it has at least one upper, one lower, one digit/punct
        assert any(c.isupper() for c in pw)
        assert any(c.islower() for c in pw)
        assert any(c.isdigit() or c in "!@#$%^&*_" for c in pw)
        result = validate_password(pw)
        assert result == ("ok", {"password": pw})

    def test_password_multiple_errors(self):
        pw = "short"
        result = validate_password(pw)
        # Should be too short, missing upper, missing digit/punct, missing lower if all uppercase
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_password_with_only_special_characters(self):
        pw = "!@#$%^&*()_+!@#$%^&*()_+"
        # Should fail: missing upper and lower case
        result = validate_password(pw)
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one lower case character" in errors

    def test_password_with_only_digits(self):
        pw = "123456789012"
        result = validate_password(pw)
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one lower case character" in errors

    def test_password_with_whitespace_only(self):
        pw = " " * 12
        result = validate_password(pw)
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_password_with_unicode_characters(self):
        pw = "ÜnicodeP@ssw0rd"
        # Should pass if all requirements are met
        result = validate_password(pw)
        assert result == ("ok", {"password": pw})

    def test_password_with_newline_and_tabs(self):
        pw = "ValidP@ssw0rd\n\t"
        # Should pass if all requirements are met
        result = validate_password(pw)
        assert result == ("ok", {"password": pw})

    def test_password_with_repeated_errors(self):
        pw = ""
        result = validate_password(pw)
        assert result == ("error", {"password": ["can't be blank"]})