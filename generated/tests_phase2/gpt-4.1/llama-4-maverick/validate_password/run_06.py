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

    def test_password_with_all_required_characters_and_length_12(self):
        password = "A1b!c2d3e4fG"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_all_required_characters_and_length_72(self):
        # 72 chars: 1 upper, 1 lower, 1 digit, 1 punctuation, rest 'a'
        password = "A" + "a" * 68 + "1!"
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Error: blank or missing password ---
    def test_none_password_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    # --- Error: length constraints ---
    def test_password_too_short(self):
        password = "A1b!c2d3"  # 9 chars
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    def test_password_too_long(self):
        password = "A" + "a" * 70 + "1!"  # 73 chars
        assert len(password) == 73
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    # --- Error: missing lowercase ---
    def test_password_missing_lowercase(self):
        password = "A1!A1!A1!A1!A1!"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]

    # --- Error: missing uppercase ---
    def test_password_missing_uppercase(self):
        password = "a1!a1!a1!a1!a1!"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one upper case character" in result[1]["password"]

    # --- Error: missing digit or punctuation ---
    def test_password_missing_digit_and_punctuation(self):
        password = "Abcdefghijkl"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one digit or punctuation character" in result[1]["password"]

    # --- Error: multiple validation failures ---
    def test_password_multiple_failures(self):
        password = "weakpassword"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 2

    def test_password_blank_and_other_errors(self):
        # None triggers only "can't be blank", not other errors
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_password_too_short_and_missing_uppercase_and_digit(self):
        password = "shortpass"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 3

    def test_password_too_long_and_missing_lowercase_and_digit(self):
        password = "A" * 73
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 3

    # --- Edge: only required character types, minimum length ---
    def test_password_with_exactly_one_of_each_required_type(self):
        password = "A" + "a" * 9 + "1!"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Edge: all errors at once ---
    def test_password_none_triggers_only_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    # --- Edge: password with only spaces (should fail all but length) ---
    def test_password_only_spaces(self):
        password = " " * 12
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 3

    # --- Edge: password with non-ASCII characters (should still require ASCII classes) ---
    def test_password_with_unicode_letters(self):
        password = "ÄäÖöÜüßéèêàçîôû"  # 14 unicode letters, no digit/punct, no ASCII uppercase
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    # --- Edge: password with only digits and punctuation, missing letters ---
    def test_password_only_digits_and_punctuation(self):
        password = "1234567890!@#"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert len(errors) == 2