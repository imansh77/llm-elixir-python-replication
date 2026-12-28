# test_validate_password.py

import pytest
from implementation import validate_password

class TestValidatePassword:
    # --- Fixtures ---
    @pytest.fixture
    def valid_password(self):
        return "ValidP@ssw0rd12"

    # --- Success cases ---
    def test_valid_password_returns_ok(self, valid_password):
        result = validate_password(valid_password)
        assert result == ("ok", {"password": valid_password})

    def test_password_with_all_required_characters(self):
        password = "A1b!cdefghijk"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_72_characters(self):
        password = "A1b!" + "x" * 68  # 4 + 68 = 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Error: blank or missing ---
    def test_none_password_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    # --- Error: type ---
    def test_non_string_password_returns_type_error(self):
        result = validate_password(123456789012)
        assert result == ("error", {"password": ["must be a string"]})

    def test_password_is_list_returns_type_error(self):
        result = validate_password(['StrongP@ssw0rd!'])
        assert result == ("error", {"password": ["must be a string"]})

    # --- Error: length ---
    def test_password_too_short_returns_length_error(self):
        password = "A1b!cdefg"  # 9 chars
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

    def test_password_too_long_returns_length_error(self):
        password = "A1b!" + "x" * 69  # 4 + 69 = 73
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be at most 72 character(s)" in result[1]["password"]

    # --- Error: missing character types ---
    def test_password_missing_uppercase(self):
        password = "validp@ssw0rd12"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one upper case character" in result[1]["password"]
        assert "at least one lower case character" not in result[1]["password"]
        assert "at least one digit or punctuation character" not in result[1]["password"]

    def test_password_missing_lowercase(self):
        password = "VALIDP@SSW0RD12"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]
        assert "at least one upper case character" not in result[1]["password"]
        assert "at least one digit or punctuation character" not in result[1]["password"]

    def test_password_missing_digit_and_punctuation(self):
        password = "ValidPasswordX"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one digit or punctuation character" in result[1]["password"]
        assert "at least one lower case character" not in result[1]["password"]
        assert "at least one upper case character" not in result[1]["password"]

    # --- Error: multiple failures ---
    def test_password_multiple_failures(self):
        password = "weakpassword"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "should be at least 12 character(s)" not in errors  # 13 chars

    def test_password_multiple_failures_short_and_missing_types(self):
        password = "short"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors  # already lowercase

    def test_password_multiple_failures_long_and_missing_types(self):
        password = "a" * 73
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at most 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    # --- Edge: exactly 12 and 72 chars with all requirements ---
    def test_password_exactly_12_chars_valid(self):
        password = "A1b!cdefghij"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_exactly_72_chars_valid(self):
        password = "A1b!" + "x" * 68  # 4 + 68 = 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Edge: punctuation only as digit/punctuation ---
    @pytest.mark.parametrize("punct", list("!?@#$%^&*_"))
    def test_password_with_each_punctuation_valid(self, punct):
        password = f"Aa{punct}" + "x" * 9  # 3 + 9 = 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Edge: digit only as digit/punctuation ---
    @pytest.mark.parametrize("digit", list("0123456789"))
    def test_password_with_each_digit_valid(self, digit):
        password = f"Aa{digit}" + "x" * 9  # 3 + 9 = 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})