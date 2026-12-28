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

    def test_password_with_all_required_characters_and_length(self):
        password = "A1b!c2d@e3f#"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_72_characters(self):
        password = "A" + "b" * 69 + "1!"
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Error: blank or None ---
    def test_password_none_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    # --- Error: not a string ---
    @pytest.mark.parametrize("bad_type", [123456789012, 12.34, [], {}, True])
    def test_password_not_string_returns_type_error(self, bad_type):
        result = validate_password(bad_type)
        assert result == ("error", {"password": ["must be a string"]})

    # --- Error: length constraints ---
    @pytest.mark.parametrize(
        "password,expected_msg",
        [
            ("Short1A!", "should be at least 12 character(s) and at most 72 character(s)"),
            ("A" * 73, "should be at least 12 character(s) and at most 72 character(s)"),
        ]
    )
    def test_password_length_errors(self, password, expected_msg):
        # Add required character types if missing for the test
        if len(password) < 12:
            # Ensure it has at least one lower, upper, and digit/punct
            password = "A1b!" + password
            password = password[:11]  # force short
        result = validate_password(password)
        assert "error" == result[0]
        assert expected_msg in result[1]["password"]

    # --- Error: missing lowercase ---
    def test_password_missing_lowercase(self):
        password = "A1!A1!A1!A1!"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one lower case character"]})

    # --- Error: missing uppercase ---
    def test_password_missing_uppercase(self):
        password = "a1!a1!a1!a1!"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one upper case character"]})

    # --- Error: missing digit or punctuation ---
    def test_password_missing_digit_or_punctuation(self):
        password = "AbcdefghijkL"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    # --- Error: multiple missing requirements ---
    def test_password_multiple_errors(self):
        password = "weakpassword"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 2

    def test_password_multiple_errors_length_and_types(self):
        password = "short"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be at least 12 character(s) and at most 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors  # 'short' has lowercase
        assert len(errors) == 3

    # --- Edge: exactly 12 characters, all requirements met ---
    def test_password_exactly_12_characters_valid(self):
        password = "A1b2C3d4E5f6"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Edge: exactly 72 characters, all requirements met ---
    def test_password_exactly_72_characters_valid(self):
        password = "A" + "b" * 69 + "1!"
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Edge: 73 characters, should fail length ---
    def test_password_73_characters_invalid(self):
        password = "A" + "b" * 70 + "1!"
        assert len(password) == 73
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be at least 12 character(s) and at most 72 character(s)" in result[1]["password"]

    # --- Edge: all requirements missing ---
    def test_password_all_requirements_missing(self):
        password = "short"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be at least 12 character(s) and at most 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 3

    # --- Edge: only punctuation, missing upper and lower ---
    def test_password_only_punctuation(self):
        password = "!@#$%^&*()_+!@#"
        assert len(password) >= 12
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert len(errors) == 2

    # --- Edge: only digits, missing upper and lower ---
    def test_password_only_digits(self):
        password = "123456789012"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert len(errors) == 2

    # --- Edge: only upper and lower, missing digit/punct ---
    def test_password_only_upper_and_lower(self):
        password = "AbcdefghijkL"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 1