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
        # Only str or None are valid inputs per spec, but test a non-str for robustness
        result = validate_password(123456789012)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_password_too_short(self):
        password = "Short1A!"
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["should be at least 12 character(s)"]}
        )

    def test_password_too_long(self):
        password = "A" * 73 + "a1!"
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["should be at most 72 character(s)"]}
        )

    def test_password_missing_uppercase(self):
        password = "lowercase1!pass"
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["at least one upper case character"]}
        )

    def test_password_missing_lowercase(self):
        password = "UPPERCASE1!PASS"
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["at least one lower case character"]}
        )

    def test_password_missing_digit_and_punctuation(self):
        password = "NoDigitsOrPunct"
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["at least one digit or punctuation character"]}
        )

    def test_password_missing_multiple_requirements(self):
        password = "weakpassword"
        result = validate_password(password)
        # Should be missing uppercase and digit/punctuation
        assert result == (
            "error",
            {
                "password": [
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            }
        )

    def test_password_too_short_and_missing_requirements(self):
        password = "short"
        result = validate_password(password)
        # Too short, missing uppercase, missing digit/punctuation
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

    def test_password_too_long_and_missing_requirements(self):
        password = "a" * 73
        result = validate_password(password)
        # Too long, missing uppercase, missing digit/punctuation
        assert result == (
            "error",
            {
                "password": [
                    "should be at most 72 character(s)",
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            }
        )

    def test_password_with_only_digits_and_punctuation(self):
        password = "1234567890!@#"
        result = validate_password(password)
        # Missing upper and lower case
        assert result == (
            "error",
            {
                "password": [
                    "at least one lower case character",
                    "at least one upper case character"
                ]
            }
        )

    def test_password_with_only_upper_and_lower(self):
        password = "Abcdefghijkl"
        result = validate_password(password)
        # Missing digit/punctuation
        assert result == (
            "error",
            {"password": ["at least one digit or punctuation character"]}
        )

    def test_password_with_only_upper_and_digit(self):
        password = "ABCDEFGHIJK1"
        result = validate_password(password)
        # Missing lower case
        assert result == (
            "error",
            {"password": ["at least one lower case character"]}
        )

    def test_password_with_only_lower_and_digit(self):
        password = "abcdefghijk1"
        result = validate_password(password)
        # Missing upper case
        assert result == (
            "error",
            {"password": ["at least one upper case character"]}
        )

    def test_valid_password_returns_ok(self, valid_password):
        result = validate_password(valid_password)
        assert result == ("ok", {"password": valid_password})

    def test_valid_password_with_max_length(self):
        password = "A" * 35 + "a" * 35 + "1!"
        # 35 upper, 35 lower, 2 digit/punct = 72 chars
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_valid_password_with_min_length(self):
        password = "A" * 6 + "a" * 5 + "1"
        # 6 upper, 5 lower, 1 digit = 12 chars
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_allowed_punctuation(self):
        for punct in "!?@#$%^&*_":
            password = f"Abcdefghijk{punct}"
            # 11 lower, 1 upper, 1 punctuation = 13 chars
            result = validate_password(password)
            assert result == ("ok", {"password": password})

    def test_password_with_multiple_errors_order(self):
        # The order of errors should match the implementation's append order
        password = ""
        result = validate_password(password)
        assert result == ("error", {"password": ["can't be blank"]})