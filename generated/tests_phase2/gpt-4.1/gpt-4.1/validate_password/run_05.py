# test_validate_password.py

import pytest
from implementation import validate_password

@pytest.fixture
def valid_password():
    # 12 chars, meets all requirements
    return "Abcdefg1!xyz"

@pytest.fixture
def long_valid_password():
    # 72 chars, meets all requirements
    return "A" + "b" * 69 + "1!"

@pytest.fixture
def too_long_password():
    # 73 chars, meets all requirements except length
    return "A" + "b" * 70 + "1!"

class TestValidatePassword:
    def test_none_password_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_string_password_returns_blank_error(self):
        result = validate_password("")
        assert result == ("error", {"password": ["can't be blank"]})

    def test_non_string_password_returns_blank_error(self):
        # Only None or missing is specified, but implementation checks type
        result = validate_password(12345)  # type: ignore
        assert result == ("error", {"password": ["can't be blank"]})

    def test_password_too_short(self):
        # 11 chars, meets all other requirements
        password = "Abcdef1!xyz"
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["should be at least 12 character(s)"]}
        )

    def test_password_too_long(self, too_long_password):
        result = validate_password(too_long_password)
        assert result == (
            "error",
            {"password": ["should be at most 72 character(s)"]}
        )

    def test_password_missing_lowercase(self):
        password = "ABCDEFGHIJK1!"
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["at least one lower case character"]}
        )

    def test_password_missing_uppercase(self):
        password = "abcdefghijk1!"
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["at least one upper case character"]}
        )

    def test_password_missing_digit_and_punctuation(self):
        password = "Abcdefghijkl"
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["at least one digit or punctuation character"]}
        )

    def test_password_missing_digit_but_has_punctuation(self):
        password = "Abcdefghijk!"
        result = validate_password(password)
        # Should pass, as punctuation is present
        assert result[0] == "ok"
        assert result[1]["password"] == password

    def test_password_missing_punctuation_but_has_digit(self):
        password = "Abcdefghijk1"
        result = validate_password(password)
        # Should pass, as digit is present
        assert result[0] == "ok"
        assert result[1]["password"] == password

    def test_password_multiple_failures(self):
        # Too short, no uppercase, no digit/punctuation
        password = "weakpass"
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

    def test_password_multiple_failures_length_and_uppercase_and_digit(self):
        password = "weakpassword"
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

    def test_valid_password(self, valid_password):
        result = validate_password(valid_password)
        assert result == ("ok", {"password": valid_password})

    def test_valid_password_with_all_required_characters(self):
        password = "StrongP@ssw0rd!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_valid_password_at_max_length(self, long_valid_password):
        result = validate_password(long_valid_password)
        assert result == ("ok", {"password": long_valid_password})

    def test_password_with_only_required_types(self):
        # 12 chars: 1 upper, 1 lower, 1 digit, 1 punctuation, rest filler
        password = "A" + "b" * 9 + "1!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_all_punctuation_no_digit(self):
        password = "Abcdefghijk!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_all_digits_no_punctuation(self):
        password = "Abcdefghijk1"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_multiple_errors_and_order(self):
        # Should include all relevant errors, order as produced by implementation
        password = "short"
        result = validate_password(password)
        # Should be too short, missing uppercase, missing digit/punctuation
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