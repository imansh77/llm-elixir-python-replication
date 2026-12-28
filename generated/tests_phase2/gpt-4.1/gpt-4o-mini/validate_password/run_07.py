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

    def test_valid_password_with_72_characters(self):
        password = "A" + "b1!" * 23 + "C"  # 1 + (3*23) + 1 = 71, add one more char
        password = password[:71] + "d"  # ensure length is 72
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Error: Blank/None ---
    def test_password_none_returns_cant_be_blank(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    # --- Error: Not a string ---
    @pytest.mark.parametrize("bad_type", [12345, 12.34, [], {}, True, b"bytes"])
    def test_password_not_string_returns_must_be_a_string(self, bad_type):
        result = validate_password(bad_type)
        assert result == ("error", {"password": ["must be a string"]})

    # --- Error: Length ---
    @pytest.mark.parametrize("password", [
        "", "short", "Ab1!", "A1b2c3d4e5", "A1b2c3d4e"  # all < 12 chars
    ])
    def test_password_too_short(self, password):
        result = validate_password(password)
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    def test_password_too_long(self):
        password = "A1b!" * 20  # 4*20=80 > 72
        assert len(password) == 80
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    # --- Error: Missing lowercase ---
    def test_password_missing_lowercase(self):
        password = "A1!A1!A1!A1!"
        result = validate_password(password)
        assert "at least one lower case character" in result[1]["password"]

    # --- Error: Missing uppercase ---
    def test_password_missing_uppercase(self):
        password = "validp@ssw0rd"
        result = validate_password(password)
        assert "at least one upper case character" in result[1]["password"]

    # --- Error: Missing digit or punctuation ---
    @pytest.mark.parametrize("password", [
        "NoDigitsOrPunctu",  # 15 chars, only letters
        "AbcdefghijkLMN",    # 14 chars, only letters
    ])
    def test_password_missing_digit_or_punctuation(self, password):
        result = validate_password(password)
        assert "at least one digit or punctuation character" in result[1]["password"]

    # --- Error: Multiple failures ---
    def test_password_multiple_failures(self):
        password = "short"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" in errors

    def test_password_multiple_character_type_failures(self):
        password = "alllowercasepassword"
        # long enough, only lowercase, no uppercase, no digit/punct
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "should be between 12 and 72 character(s)" not in errors
        assert "at least one lower case character" not in errors

    # --- Edge: Exactly 12 and 72 chars ---
    def test_password_exactly_12_characters(self):
        password = "A1b2c3d4E5f6"
        assert len(password) == 12
        result = validate_password(password)
        assert result[0] == "ok"

    def test_password_exactly_72_characters(self):
        password = "A1b!" * 18  # 4*18=72
        assert len(password) == 72
        # Contains uppercase, lowercase, digit, punctuation
        result = validate_password(password)
        assert result[0] == "ok"

    # --- Edge: Only required characters, minimal valid ---
    def test_password_minimal_valid(self):
        password = "A" + "b" * 10 + "1"  # 1 upper, 10 lower, 1 digit = 12 chars
        assert len(password) == 12
        result = validate_password(password)
        assert result[0] == "ok"

    # --- Error: Only whitespace ---
    def test_password_only_whitespace(self):
        password = " " * 12
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    # --- Error: All requirements missing except length ---
    def test_password_all_letters_same_case(self):
        password = "abcdefghijkL"  # 12 chars, only one uppercase
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one digit or punctuation character" in errors

    # --- Error: All requirements missing, short length ---
    def test_password_all_requirements_missing_and_too_short(self):
        password = "abc"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" in errors