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
        password = "A1b!cdefg"  # 9 chars
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors

    def test_password_too_long(self):
        password = "A1b!" + "x" * 69  # 4 + 69 = 73 chars
        assert len(password) == 73
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors

    # --- Complexity errors ---
    def test_password_missing_lowercase(self):
        password = "A1!A1!A1!A1!"  # 12 chars, no lowercase
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one lower case character" in errors

    def test_password_missing_uppercase(self):
        password = "a1!a1!a1!a1!"  # 12 chars, no uppercase
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors

    def test_password_missing_digit_and_punctuation(self):
        password = "Abcdefghijkl"  # 12 chars, no digit or punctuation
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one digit or punctuation character" in errors

    def test_password_missing_digit_but_has_punctuation(self):
        password = "Abcdefghij!k"  # 12 chars, has punctuation
        result = validate_password(password)
        assert result[0] == "ok"

    def test_password_missing_punctuation_but_has_digit(self):
        password = "Abcdefghij1k"  # 12 chars, has digit
        result = validate_password(password)
        assert result[0] == "ok"

    # --- Multiple errors ---
    def test_password_multiple_complexity_errors(self):
        password = "weakpassword"  # 13 chars, all lowercase
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors
        assert "should be between 12 and 72 character(s)" not in errors

    def test_password_multiple_errors_length_and_complexity(self):
        password = "short"  # 5 chars, all lowercase
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_password_all_errors(self):
        password = ""  # empty string
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    # --- Edge cases ---
    def test_password_with_only_required_characters(self):
        password = "A1bcdefghijk"  # 12 chars, has upper, lower, digit
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_only_punctuation(self):
        password = "A!bcdefghijk"  # 12 chars, has upper, lower, punctuation
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_all_types_and_max_length(self):
        password = "A1b!" + "x" * 68  # 72 chars, has all required types
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_unicode_characters(self):
        password = "A1b!cdefghij😊"  # 13 chars, has all required types
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_whitespace(self):
        password = "A1b!cdefg hij"  # 12 chars, includes space
        result = validate_password(password)
        assert result == ("ok", {"password": password})