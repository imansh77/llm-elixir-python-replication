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

    def test_password_with_length_72(self):
        # 70 chars + 1 uppercase + 1 digit
        password = "a" * 70 + "A1"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Error: blank or missing password ---
    def test_none_password_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    # --- Error: length constraints ---
    @pytest.mark.parametrize(
        "password",
        [
            "",  # empty string
            "Short1A!",  # 8 chars
            "aA1" * 3,   # 9 chars
            "aA1" * 4,   # 12 chars, valid
            "a" * 73 + "A1",  # 75 chars
            "A" * 73 + "a1",  # 75 chars
        ]
    )
    def test_password_too_short_or_too_long(self, password):
        # Only test for length errors if password is not valid length
        if len(password) < 12 or len(password) > 72:
            result = validate_password(password)
            assert "should be between 12 and 72 character(s)" in result[1]["password"]

    def test_password_exactly_12_and_72_are_valid(self):
        pw_12 = "A1b2c3d4e5F6"
        pw_72 = "A" * 35 + "a" * 35 + "1!"
        assert validate_password(pw_12)[0] == "ok"
        assert validate_password(pw_72)[0] == "ok"

    # --- Error: missing lowercase ---
    def test_password_missing_lowercase(self):
        password = "A1!A1!A1!A1!"
        result = validate_password(password)
        assert "at least one lower case character" in result[1]["password"]

    # --- Error: missing uppercase ---
    def test_password_missing_uppercase(self):
        password = "a1!a1!a1!a1!"
        result = validate_password(password)
        assert "at least one upper case character" in result[1]["password"]

    # --- Error: missing digit or punctuation ---
    @pytest.mark.parametrize(
        "password",
        [
            "Abcdefghijkl",  # only letters
            "AbcdefghijkL",  # only letters, upper and lower
        ]
    )
    def test_password_missing_digit_or_punctuation(self, password):
        result = validate_password(password)
        assert "at least one digit or punctuation character" in result[1]["password"]

    # --- Error: multiple validation failures ---
    def test_multiple_errors_all_reported(self):
        password = "short"  # too short, missing upper, missing digit/punct
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors  # 'short' has lowercase

    def test_multiple_errors_missing_all_types(self):
        password = "A" * 8  # too short, only uppercase
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one upper case character" not in errors

    # --- Error: all requirements missing except length ---
    def test_password_only_length_valid(self):
        password = "a" * 12  # valid length, only lowercase
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors
        assert "should be between 12 and 72 character(s)" not in errors

    # --- Error: all requirements missing except uppercase ---
    def test_password_only_uppercase_and_length(self):
        password = "A" * 12
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one upper case character" not in errors

    # --- Error: all requirements missing except digit/punctuation ---
    @pytest.mark.parametrize("password", [
        "1" * 12,
        "!" * 12,
        "9" * 12,
        "*" * 12,
    ])
    def test_password_only_digit_or_punctuation_and_length(self, password):
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" not in errors

    # --- Error: password is empty string ---
    def test_password_empty_string(self):
        result = validate_password("")
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    # --- Error: password is whitespace only ---
    def test_password_whitespace_only(self):
        password = " " * 12
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    # --- Success: password with all required types at boundaries ---
    def test_password_with_required_types_at_edges(self):
        password = "a" * 10 + "A1"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Success: password with only required characters ---
    def test_password_with_minimum_required_characters(self):
        password = "aA1" + "b" * 9  # 12 chars, has lower, upper, digit
        result = validate_password(password)
        assert result == ("ok", {"password": password})