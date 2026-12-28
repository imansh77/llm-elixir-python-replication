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

    def test_valid_password_with_min_length(self):
        password = "A1b!c2d3e4f5"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_valid_password_with_max_length(self):
        password = "A1" + "b" * 68 + "!"
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Blank and type errors ---
    def test_none_password_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_non_string_password_returns_type_error(self):
        result = validate_password(123456789012)
        assert result == ("error", {"password": ["must be a string"]})

    def test_empty_string_password_returns_length_and_complexity_errors(self):
        result = validate_password("")
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    # --- Length errors ---
    def test_password_too_short(self):
        password = "A1b!c2d3"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors

    def test_password_too_long(self):
        password = "A1" + "b" * 71 + "!"
        assert len(password) == 74
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors

    # --- Complexity errors ---
    def test_password_missing_lowercase(self):
        password = "A1!A1!A1!A1!"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one lower case character" in errors

    def test_password_missing_uppercase(self):
        password = "a1!a1!a1!a1!"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one upper case character" in errors

    def test_password_missing_digit_and_punctuation(self):
        password = "Abcdefghijkl"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one digit or punctuation character" in errors

    # --- Multiple errors ---
    def test_password_multiple_complexity_errors(self):
        password = "weakpassword"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 2

    def test_password_multiple_length_and_complexity_errors(self):
        password = "short"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors  # 'short' has lowercase
        assert len(errors) == 3

    def test_password_all_errors(self):
        password = ""
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 4

    # --- Edge cases ---
    def test_password_with_only_special_characters(self):
        password = "!@#$%^&*()_+!@#$%^&*()_+"
        # Should fail: no lowercase, no uppercase, but has punctuation
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" not in errors

    def test_password_with_only_digits(self):
        password = "123456789012"
        # Should fail: no lowercase, no uppercase, but has digit
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" not in errors

    def test_password_with_unicode_letters(self):
        password = "Äbcdefghijk1"
        # Should fail: no ASCII uppercase (Ä is not [A-Z]), but has lowercase and digit
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one upper case character" in errors

    def test_password_with_exactly_12_characters(self):
        password = "A1b2c3d4e5F6"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_exactly_72_characters(self):
        password = "A1" + "b" * 68 + "C"
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})