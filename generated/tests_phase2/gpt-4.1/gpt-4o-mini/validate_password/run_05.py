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
        password = "A1" + "b" * 68 + "Z!"
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Error: Blank/None ---
    def test_none_password_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    # --- Error: Not a string ---
    @pytest.mark.parametrize("bad_type", [12345, 12.34, [], {}, True, b"bytes"])
    def test_non_string_password_returns_type_error(self, bad_type):
        result = validate_password(bad_type)
        assert result == ("error", {"password": ["must be a string"]})

    # --- Error: Length ---
    def test_password_too_short(self):
        password = "A1b!"
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    def test_password_too_long(self):
        password = "A1b" + "c" * 70 + "Z!"
        assert len(password) == 74
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    # --- Error: Missing character types ---
    def test_password_missing_uppercase(self):
        password = "lowercase1!abc"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one upper case character" in result[1]["password"]

    def test_password_missing_lowercase(self):
        password = "UPPERCASE1!ABC"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]

    def test_password_missing_digit_and_punctuation(self):
        password = "NoDigitsOrPunct"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one digit or punctuation character" in result[1]["password"]

    # --- Error: Multiple validation failures ---
    def test_password_multiple_failures(self):
        password = "short"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" in errors

    def test_password_multiple_character_type_failures(self):
        password = "alllowercasepassword"
        # Too short? Let's make it valid length but missing types
        password = "alllowercasepw"  # 14 chars, no uppercase, no digit/punct
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_password_all_errors(self):
        password = ""
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    # --- Edge: Only punctuation and digits, missing letters ---
    def test_password_only_digits_and_punct(self):
        password = "1234567890!@#$"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors

    # --- Edge: Only uppercase, lowercase, but no digit/punct ---
    def test_password_only_letters(self):
        password = "Abcdefghijklmnop"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one digit or punctuation character" in errors

    # --- Edge: Only lowercase and digit, missing uppercase ---
    def test_password_lowercase_and_digit(self):
        password = "lowercase123456"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors

    # --- Edge: Only uppercase and digit, missing lowercase ---
    def test_password_uppercase_and_digit(self):
        password = "UPPERCASE123456"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one lower case character" in errors

    # --- Edge: Only uppercase and punctuation, missing lowercase ---
    def test_password_uppercase_and_punct(self):
        password = "UPPERCASE!!!!!!!"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one lower case character" in errors

    # --- Edge: Only lowercase and punctuation, missing uppercase ---
    def test_password_lowercase_and_punct(self):
        password = "lowercase!!!!!!!"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors

    # --- Example from spec: weak password ---
    def test_spec_example_weak_password(self):
        password = "weakpassword"
        result = validate_password(password)
        assert result == (
            "error",
            {
                "password": [
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            }
        )

    # --- Example from spec: strong password ---
    def test_spec_example_strong_password(self):
        password = "StrongP@ssw0rd!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})