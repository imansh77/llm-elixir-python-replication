# test_validate_password.py

import pytest
from implementation import validate_password

@pytest.fixture
def valid_password():
    # Meets all requirements: length, upper, lower, digit, punctuation
    return "ValidP@ssw0rd12"

class TestValidatePassword:
    def test_none_password_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_string_password_returns_blank_error(self):
        result = validate_password("")
        assert result == ("error", {"password": ["can't be blank"]})

    def test_non_string_password_returns_blank_error(self):
        # Only str or None are valid inputs per spec, but implementation checks type
        result = validate_password(123456789012)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_password_too_short(self):
        # 11 chars, meets all other requirements
        password = "Abcdefg1!@#"
        assert len(password) == 11
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["should be at least 12 character(s)"]}
        )

    def test_password_too_long(self):
        # 73 chars, meets all other requirements
        password = "A" * 36 + "b" * 36 + "1"
        assert len(password) == 73
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["should be at most 72 character(s)"]}
        )

    def test_password_missing_uppercase(self):
        # 12 chars, has lower, digit, punctuation, but no uppercase
        password = "validp@ssw0rd"
        assert len(password) == 13
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["at least one upper case character"]}
        )

    def test_password_missing_lowercase(self):
        # 12 chars, has upper, digit, punctuation, but no lowercase
        password = "VALIDP@SSW0RD"
        assert len(password) == 13
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["at least one lower case character"]}
        )

    def test_password_missing_digit_and_punctuation(self):
        # 12 chars, has upper and lower, but no digit or punctuation
        password = "ValidPassword"
        assert len(password) == 13
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["at least one digit or punctuation character"]}
        )

    def test_password_missing_multiple_requirements(self):
        # No upper, no digit/punctuation, too short
        password = "weakpass"
        assert len(password) == 8
        result = validate_password(password)
        assert result == (
            "error",
            {
                "password": [
                    "should be at least 12 character(s)",
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            }
        )

    def test_password_missing_all_character_types(self):
        # Only length is valid
        password = "a" * 12
        assert len(password) == 12
        result = validate_password(password)
        assert result == (
            "error",
            {
                "password": [
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            }
        )

    def test_password_with_only_digits_and_symbols(self):
        # No upper or lower case
        password = "1234567890!@#"
        assert len(password) == 13
        result = validate_password(password)
        assert result == (
            "error",
            {
                "password": [
                    "at least one lower case character",
                    "at least one upper case character"
                ]
            }
        )

    def test_password_with_all_requirements(self, valid_password):
        result = validate_password(valid_password)
        assert result == ("ok", {"password": valid_password})

    def test_password_with_minimum_length_and_all_requirements(self):
        password = "A1b!c2d3e4f5"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_maximum_length_and_all_requirements(self):
        # 72 chars: 1 upper, 1 lower, 1 digit, 1 punctuation, rest filler
        password = "A" + "b" * 68 + "1" + "!"
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_multiple_errors_order(self):
        # Should return all errors in the order checked in implementation
        password = ""
        result = validate_password(password)
        assert result == ("error", {"password": ["can't be blank"]})

        password = "short"
        result = validate_password(password)
        assert result == (
            "error",
            {
                "password": [
                    "should be at least 12 character(s)",
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            }
        )

    def test_password_with_only_upper_and_lower(self):
        # No digit or punctuation
        password = "AbcdefghijkL"
        assert len(password) == 12
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["at least one digit or punctuation character"]}
        )

    def test_password_with_only_upper_and_digit(self):
        # No lower case
        password = "A1B2C3D4E5F6"
        assert len(password) == 12
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["at least one lower case character"]}
        )

    def test_password_with_only_lower_and_digit(self):
        # No upper case
        password = "a1b2c3d4e5f6"
        assert len(password) == 12
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["at least one upper case character"]}
        )

    def test_password_with_only_upper_and_punctuation(self):
        # No lower case
        password = "A!B@C#D$E%F^"
        assert len(password) == 12
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["at least one lower case character"]}
        )

    def test_password_with_only_lower_and_punctuation(self):
        # No upper case
        password = "a!b@c#d$e%f^"
        assert len(password) == 12
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["at least one upper case character"]}
        )