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
        password = "A1b!c2d3e4f5"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_valid_password_with_72_characters(self):
        password = "A" + "b1!" * 23 + "C"  # 1 + 69 + 1 = 71, add one more
        password = password[:71] + "d"  # ensure 72 chars
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Blank and None cases ---
    def test_password_none_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    # --- Length validation ---
    def test_password_too_short_returns_length_error(self):
        password = "Abc1!def"
        result = validate_password(password)
        assert result == ("error", {"password": ["should be at least 12 character(s)"]})

    def test_password_too_long_returns_length_error(self):
        password = "A" + "b1!" * 24 + "C"  # 1 + 72 + 1 = 74
        password = password[:73] + "d"  # 74 chars
        assert len(password) == 74
        result = validate_password(password)
        assert result == ("error", {"password": ["should be at most 72 character(s)"]})

    # --- Character class validation ---
    def test_password_missing_lowercase(self):
        password = "ABCDEFGHIJKL1!"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_password_missing_uppercase(self):
        password = "abcdefghijk1!"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_password_missing_digit_and_punctuation(self):
        password = "Abcdefghijkl"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    # --- Multiple errors ---
    def test_password_multiple_errors(self):
        password = "weakpassword"
        result = validate_password(password)
        # No uppercase, no digit/punctuation, but length is OK
        assert result == (
            "error",
            {
                "password": [
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            }
        )

    def test_password_too_short_and_missing_classes(self):
        password = "short"
        result = validate_password(password)
        # Too short, no uppercase, no digit/punctuation
        assert result == (
            "error",
            {
                "password": [
                    "should be at least 12 character(s)",
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            }
        )

    def test_password_too_long_and_missing_classes(self):
        password = "a" * 73
        result = validate_password(password)
        # Too long, no uppercase, no digit/punctuation
        assert result == (
            "error",
            {
                "password": [
                    "should be at most 72 character(s)",
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            }
        )

    def test_password_all_errors(self):
        password = ""
        result = validate_password(password)
        # Too short, no lowercase, no uppercase, no digit/punctuation
        assert result == (
            "error",
            {
                "password": [
                    "should be at least 12 character(s)",
                    "at least one lower case character",
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            }
        )

    # --- Edge cases for character classes ---
    @pytest.mark.parametrize(
        "password,missing_message",
        [
            ("A" * 12, "at least one lower case character"),
            ("a" * 12, "at least one upper case character"),
            ("Abcdefghijkl", "at least one digit or punctuation character"),
            ("123456789012", "at least one lower case character"),
            ("!@#$%^&*()_+", "at least one lower case character"),
        ]
    )
    def test_missing_character_classes(self, password, missing_message):
        result = validate_password(password)
        assert missing_message in result[1]["password"]

    # --- Boundary tests ---
    def test_password_length_exactly_12(self):
        password = "Abcdefg1!Hij"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_length_exactly_72(self):
        # 1 upper, 1 lower, 1 digit, 1 punctuation, rest fill
        password = "A" + "b" * 68 + "1!"
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_length_11(self):
        password = "Abcdefg1!Hi"
        assert len(password) == 11
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

    def test_password_length_73(self):
        password = "A" + "b" * 70 + "1!"
        assert len(password) == 73
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be at most 72 character(s)" in result[1]["password"]