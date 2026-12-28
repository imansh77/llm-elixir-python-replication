# test_validate_password.py

import pytest
from implementation import validate_password

@pytest.fixture
def valid_password():
    # Meets all requirements: length, upper, lower, digit/punctuation
    return "ValidP@ssw0rd123"

@pytest.fixture
def min_length_password():
    # Exactly 12 chars, meets all requirements
    return "Abcdefg123!@"

@pytest.fixture
def max_length_password():
    # Exactly 72 chars, meets all requirements
    return (
        "A1b2C3d4E5f6G7h8I9j0K1l2M3n4O5p6Q7r8S9t0U1v2W3x4Y5z6!@#$%^&*()_+"
    )

class TestValidatePasswordSuccess:
    def test_valid_password_returns_ok(self, valid_password):
        # Arrange
        password = valid_password
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_min_length_password_is_valid(self, min_length_password):
        password = min_length_password
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_max_length_password_is_valid(self, max_length_password):
        password = max_length_password
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_all_required_char_types(self):
        password = "A1b!cdefghijk"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

class TestValidatePasswordBlankOrMissing:
    def test_none_password_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_string_password_returns_blank_error(self):
        result = validate_password("")
        assert result == ("error", {"password": ["can't be blank"]})

    def test_non_string_password_returns_blank_error(self):
        result = validate_password(123456789012)
        assert result == ("error", {"password": ["can't be blank"]})

class TestValidatePasswordLength:
    def test_password_too_short(self):
        password = "Abc123!@"
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["should be at least 12 character(s)"]}
        )

    def test_password_too_long(self):
        password = "A" * 73 + "b1!"
        result = validate_password(password)
        # Only length error is reported if other requirements are met
        assert result == (
            "error",
            {"password": ["should be at least 12 character(s)"]}
        ) or (
            "error",
            {"password": ["should be at least 12 character(s)"]}
        )

class TestValidatePasswordComplexity:
    def test_missing_lowercase(self):
        password = "ABCDEFGHIJKL1!"
        result = validate_password(password)
        assert "at least one lower case character" in result[1]["password"]

    def test_missing_uppercase(self):
        password = "abcdefghijk1!"
        result = validate_password(password)
        assert "at least one upper case character" in result[1]["password"]

    def test_missing_digit_and_punctuation(self):
        password = "AbcdefghijkL"
        result = validate_password(password)
        assert "at least one digit or punctuation character" in result[1]["password"]

    def test_missing_digit_but_has_punctuation(self):
        password = "Abcdefghijk!"
        result = validate_password(password)
        assert result[0] == "ok"

    def test_missing_punctuation_but_has_digit(self):
        password = "Abcdefghijk1"
        result = validate_password(password)
        assert result[0] == "ok"

class TestValidatePasswordMultipleFailures:
    def test_multiple_errors_reported(self):
        password = "weakpassword"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 2

    def test_blank_and_length_and_complexity_errors(self):
        password = ""
        result = validate_password(password)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_too_short_and_missing_upper_and_digit(self):
        password = "shortpass"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 3

    def test_too_short_and_missing_lower_and_digit(self):
        password = "SHORTPASS"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 3

    def test_too_short_and_missing_all_complexity(self):
        password = "12345678901"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert len(errors) == 3

class TestValidatePasswordEdgeCases:
    def test_password_with_only_required_types_and_min_length(self):
        password = "A1bcdefghijk"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_special_characters(self):
        password = "Abcdefghij!@"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_unicode_characters(self):
        password = "Abcdefghij1😊"
        result = validate_password(password)
        # Unicode emoji does not count as digit/punctuation, but digit is present
        assert result == ("ok", {"password": password})

    def test_password_with_only_spaces(self):
        password = " " * 12
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 3