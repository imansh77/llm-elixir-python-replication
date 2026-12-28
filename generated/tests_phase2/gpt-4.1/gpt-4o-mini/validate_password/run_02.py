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
        password = "A1b!cdefghij"  # 12 chars, meets all requirements
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_valid_password_with_max_length(self):
        password = "A1b!" + "x" * 68  # 4 + 68 = 72 chars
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

    # --- Length errors ---
    @pytest.mark.parametrize("password", [
        "",  # empty string
        "Short1A!",  # 8 chars
        "A1b!cdefgh",  # 11 chars
    ])
    def test_password_too_short(self, password):
        result = validate_password(password)
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    def test_password_too_long(self):
        password = "A1b!" + "x" * 69  # 4 + 69 = 73 chars
        assert len(password) == 73
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    # --- Character class errors ---
    def test_missing_lowercase(self):
        password = "A1!A1!A1!A1!"  # 12 chars, no lowercase
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]

    def test_missing_uppercase(self):
        password = "a1!a1!a1!a1!"  # 12 chars, no uppercase
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one upper case character" in result[1]["password"]

    def test_missing_digit_or_punctuation(self):
        password = "AbcdefghijkL"  # 12 chars, no digit or punctuation
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one digit or punctuation character" in result[1]["password"]

    # --- Multiple errors ---
    def test_multiple_errors_all_missing(self):
        password = "short"  # too short, missing upper, digit/punct
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        # Lowercase is present, so not expected

    def test_multiple_errors_missing_upper_and_digit(self):
        password = "weakpassword"  # 13 chars, no uppercase, no digit/punct
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 2

    def test_multiple_errors_missing_lower_and_digit(self):
        password = "PASSWORDPASSWORD"  # 16 chars, no lowercase, no digit/punct
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 2

    def test_multiple_errors_missing_lower_and_upper(self):
        password = "1234567890!@"  # 12 chars, no lower, no upper
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert len(errors) == 2

    def test_all_character_classes_present(self):
        password = "aA1!bcdefghij"  # 13 chars, all classes present
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Edge: Only required characters, min length ---
    def test_min_length_with_all_required_classes(self):
        password = "A1bcdefghijk"  # 12 chars, has upper, lower, digit
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Edge: Only punctuation as digit/punct ---
    @pytest.mark.parametrize("punct", list("!?@#$%^&*_"))
    def test_punctuation_satisfies_digit_or_punct(self, punct):
        password = f"Aa{punct}bcdefghij"  # 12 chars, has upper, lower, punctuation
        result = validate_password(password)
        assert result == ("ok", {"password": password})