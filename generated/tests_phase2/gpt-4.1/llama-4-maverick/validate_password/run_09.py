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

    def test_password_with_all_required_characters(self):
        password = "A1b!cdefghij"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_maximum_length(self):
        password = "A1b!" + "x" * 68  # 4 + 68 = 72
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Error: blank or None ---
    def test_password_none_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    # --- Error: not a string ---
    @pytest.mark.parametrize("bad_type", [123, 12.5, [], {}, True, b"bytes"])
    def test_password_not_string_returns_type_error(self, bad_type):
        result = validate_password(bad_type)
        assert result == ("error", {"password": ["must be a string"]})

    # --- Error: too short ---
    def test_password_too_short_returns_length_error(self):
        password = "A1b!cdefg"  # 10 chars
        result = validate_password(password)
        assert result == ("error", {"password": ["should be at least 12 character(s)"]})

    def test_password_just_below_min_length(self):
        password = "A1b!cdefghi"  # 11 chars
        result = validate_password(password)
        assert result == ("error", {"password": ["should be at least 12 character(s)"]})

    # --- Error: too long ---
    def test_password_too_long_returns_length_error(self):
        password = "A1b!" + "x" * 69  # 4 + 69 = 73
        assert len(password) == 73
        result = validate_password(password)
        assert result == ("error", {"password": ["should be at most 72 character(s)"]})

    # --- Error: missing lowercase ---
    def test_password_missing_lowercase(self):
        password = "A1!A1!A1!A1!"  # 12 chars, no lowercase
        result = validate_password(password)
        assert "at least one lower case character" in result[1]["password"]
        assert result[0] == "error"

    # --- Error: missing uppercase ---
    def test_password_missing_uppercase(self):
        password = "a1!a1!a1!a1!"  # 12 chars, no uppercase
        result = validate_password(password)
        assert "at least one upper case character" in result[1]["password"]
        assert result[0] == "error"

    # --- Error: missing digit or punctuation ---
    def test_password_missing_digit_or_punctuation(self):
        password = "Abcdefghijkl"  # 12 chars, no digit or punctuation
        result = validate_password(password)
        assert "at least one digit or punctuation character" in result[1]["password"]
        assert result[0] == "error"

    # --- Multiple errors ---
    def test_password_multiple_errors(self):
        password = "short"  # too short, missing uppercase, missing digit/punct
        result = validate_password(password)
        errors = result[1]["password"]
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_password_missing_all_character_types(self):
        password = "abcdefghijkz"  # 12 chars, all lowercase
        result = validate_password(password)
        errors = result[1]["password"]
        assert result[0] == "error"
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "should be at least 12 character(s)" not in errors

    def test_password_missing_upper_and_digit(self):
        password = "abcdefghijkz"  # 12 chars, all lowercase
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_password_missing_lower_and_digit(self):
        password = "ABCDEFGHIJKZ"  # 12 chars, all uppercase
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_password_missing_lower_and_upper(self):
        password = "1234567890!@"  # 12 chars, digits and punctuation only
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors

    # --- Edge: exactly min and max length with all requirements ---
    def test_password_exactly_min_length(self):
        password = "A1b!cdefghij"  # 12 chars, all requirements
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_exactly_max_length(self):
        password = "A1b!" + "x" * 68  # 4 + 68 = 72
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Edge: all required characters at the end ---
    def test_password_requirements_at_end(self):
        password = "x" * 69 + "A1!"  # 69 + 3 = 72
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Edge: all required characters at the start ---
    def test_password_requirements_at_start(self):
        password = "A1!" + "x" * 69  # 3 + 69 = 72
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})