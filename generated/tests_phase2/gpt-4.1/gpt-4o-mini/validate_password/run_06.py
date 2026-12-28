# test_validate_password.py

import pytest
from implementation import validate_password

class TestValidatePassword:
    # --- Fixtures ---
    @pytest.fixture
    def valid_password(self):
        return "ValidP@ssw0rd1"

    # --- Success cases ---
    def test_valid_password_returns_ok(self, valid_password):
        result = validate_password(valid_password)
        assert result == ("ok", {"password": valid_password})

    def test_valid_password_with_all_required_characters(self):
        password = "A1b!c2d@e3f#"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_length_12_and_all_requirements(self):
        password = "A1b2c3d4e5F!"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_length_72_and_all_requirements(self):
        password = "A1" + "b" * 68 + "C!"
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Blank and type errors ---
    def test_password_none_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_password_not_a_string_returns_type_error(self):
        result = validate_password(123456789012)
        assert result == ("error", {"password": ["must be a string"]})

    # --- Length errors ---
    def test_password_too_short_returns_length_error(self):
        password = "A1bC!d"
        assert len(password) < 12
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    def test_password_too_long_returns_length_error(self):
        password = "A1" + "b" * 71 + "C!"
        assert len(password) > 72
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    # --- Character class errors ---
    def test_password_missing_lowercase(self):
        password = "A1!A1!A1!A1!"
        assert not any(c.islower() for c in password)
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]

    def test_password_missing_uppercase(self):
        password = "a1!a1!a1!a1!"
        assert not any(c.isupper() for c in password)
        result = validate_password(password)
        assert "at least one upper case character" in result[1]["password"]

    def test_password_missing_digit_and_punctuation(self):
        password = "AbcdefghijkL"
        assert not any(c.isdigit() or c in "!?@#$%^&*_" for c in password)
        result = validate_password(password)
        assert "at least one digit or punctuation character" in result[1]["password"]

    # --- Multiple errors ---
    def test_password_multiple_errors(self):
        password = "short"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" in errors

    def test_password_missing_upper_and_digit(self):
        password = "weakpassword"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 2

    def test_password_missing_lower_and_digit(self):
        password = "WEAKPASSWORD"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 2

    def test_password_missing_lower_and_upper(self):
        password = "1234567890!@"
        assert len(password) >= 12
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert len(errors) == 2

    def test_password_missing_all_character_types_and_too_short(self):
        password = "123"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors

    # --- Edge cases for boundaries ---
    def test_password_exactly_12_characters(self):
        password = "A1b2c3d4E5f6"
        assert len(password) == 12
        result = validate_password(password)
        assert result[0] == "ok"

    def test_password_exactly_72_characters(self):
        password = "A1" + "b" * 68 + "C!"
        assert len(password) == 72
        result = validate_password(password)
        assert result[0] == "ok"

    def test_password_just_below_minimum_length(self):
        password = "A1b2c3d4E5f"
        assert len(password) == 11
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    def test_password_just_above_maximum_length(self):
        password = "A1" + "b" * 70 + "C!"
        assert len(password) == 73
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]