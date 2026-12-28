"""
Comprehensive pytest test suite for validate_password function.

Implementation under test is expected to be located in `implementation.py`
in the same directory as this test file.
"""

import pytest
from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing / None password inputs."""

    def test_none_password_returns_error(self):
        status, result = validate_password(None)

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_none_password_error_map_has_single_message(self):
        _, result = validate_password(None)

        assert len(result["password"]) == 1
        assert "can't be blank" in result["password"]


class TestValidatePasswordTypeValidation:
    """Tests for non-string password inputs."""

    @pytest.mark.parametrize("invalid_password", [
        123456789012,
        12.34,
        True,
        False,
        ["StrongP@ssw0rd!"],
        {"password": "StrongP@ssw0rd!"},
        (1, 2, 3),
    ])
    def test_non_string_password_returns_error(self, invalid_password):
        status, result = validate_password(invalid_password)

        assert status == "error"
        assert "password" in result
        assert isinstance(result["password"], list)


class TestValidatePasswordLength:
    """Tests for length constraints (12 to 72 characters)."""

    def test_password_too_short_returns_error(self):
        short_password = "Sh0rt!"  # less than 12 chars
        status, result = validate_password(short_password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_11_chars_fails(self):
        password = "Ab1!Ab1!Ab1"  # 11 characters
        assert len(password) == 11

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_12_chars_passes_length_check(self):
        password = "Ab1!Ab1!Ab12"  # 12 characters, meets complexity too
        assert len(password) == 12

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_72_chars_passes_length_check(self):
        # Build a 72-character password meeting complexity requirements
        password = "Aa1!" * 18  # 4 * 18 = 72 characters
        assert len(password) == 72

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_73_chars_fails_length_check(self):
        password = "Aa1!" * 18 + "X"  # 73 characters
        assert len(password) == 73

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]

    def test_empty_string_password_returns_multiple_errors(self):
        status, result = validate_password("")

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_very_long_password_returns_length_error(self):
        password = "Aa1!" * 50  # 200 characters, way too long
        status, result = validate_password(password)

        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for character complexity requirements."""

    def test_missing_lowercase_returns_error(self):
        password = "STRONGP@SSW0RD!"  # no lowercase
        status, result = validate_password(password)

        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase_returns_error(self):
        password = "strongp@ssw0rd!"  # no uppercase
        status, result = validate_password(password)

        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation_returns_error(self):
        password = "StrongPasswordOnly"  # no digit/punctuation
        status, result = validate_password(password)

        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_weak_password_missing_upper_and_digit(self):
        status, result = validate_password("weakpassword")

        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]

    def test_password_with_only_digits_fails_complexity(self):
        password = "123456789012"  # 12 chars, all digits
        status, result = validate_password(password)

        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" not in result["password"]

    def test_password_with_only_uppercase_fails_complexity(self):
        password = "ABCDEFGHIJKL"  # 12 chars, all uppercase letters
        status, result = validate_password(password)

        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one upper case character" not in result["password"]

    def test_password_with_only_lowercase_fails_complexity(self):
        password = "abcdefghijkl"  # 12 chars, all lowercase letters
        status, result = validate_password(password)

        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]

    @pytest.mark.parametrize("special_char", [
        "!", "?", "@", "#", "$", "%", "^", "&", "*", "_"
    ])
    def test_various_punctuation_chars_satisfy_complexity(self, special_char):
        password = f"StrongPassword{special_char}"
        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    @pytest.mark.parametrize("digit", "0123456789")
    def test_various_digits_satisfy_complexity(self, digit):
        password = f"StrongPassword{digit}"
        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordSuccess:
    """Tests for valid, strong passwords."""

    def test_strong_password_returns_ok(self):
        password = "StrongP@ssw0rd!"
        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_unmodified_on_success(self):
        password = "AnotherStr0ng#Pass"
        status, result = validate_password(password)

        assert status == "ok"
        assert result["password"] == password
        assert result["password"] is password

    @pytest.mark.parametrize("password", [
        "StrongP@ssw0rd!",
        "AnotherStr0ng#Pass",
        "V3ryS3cur3P@ssword",
        "C0mplex!tyMatters",
        "Ungu3ssable_P4ss",
    ])
    def test_multiple_strong_passwords_pass(self, password):
        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_unicode_but_valid_ascii_complexity(self):
        # Ensure unicode chars don't break length/complexity but still valid
        password = "StrongP@ss1é" + "X" * 2  # ensure length >= 12
        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordMultipleErrors:
    """Tests to verify multiple validation errors are aggregated correctly."""

    def test_short_and_weak_password_returns_multiple_errors(self):
        password = "abc"  # too short, missing uppercase, missing digit/punct
        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_all_complexity_errors_but_correct_length(self):
        password = "111111111111"  # 12 digits only
        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" not in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" not in errors

    def test_error_map_structure_is_correct(self):
        status, result = validate_password("short")

        assert status == "error"
        assert isinstance(result, dict)
        assert "password" in result
        assert isinstance(result["password"], list)
        assert all(isinstance(msg, str) for msg in result["password"])


class TestValidatePasswordReturnTypes:
    """Tests to verify overall return type structure."""

    def test_success_return_is_tuple_of_length_two(self):
        result = validate_password("StrongP@ssw0rd!")

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_return_is_tuple_of_length_two(self):
        result = validate_password(None)

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_is_ok_string(self):
        status, _ = validate_password("StrongP@ssw0rd!")
        assert status == "ok"

    def test_error_status_is_error_string(self):
        status, _ = validate_password(None)
        assert status == "error"

    def test_success_payload_is_dict_with_password_key(self):
        _, payload = validate_password("StrongP@ssw0rd!")
        assert isinstance(payload, dict)
        assert "password" in payload
        assert isinstance(payload["password"], str)

    def test_error_payload_is_dict_with_password_key(self):
        _, payload = validate_password(None)
        assert isinstance(payload, dict)
        assert "password" in payload
        assert isinstance(payload["password"], list)


class TestValidatePasswordEdgeCases:
    """Additional edge cases for robustness."""

    def test_password_with_only_special_characters_and_length_ok(self):
        password = "!@#$%^&*_!@#"  # 12 chars, all punctuation
        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" not in errors

    def test_password_with_whitespace_only_fails_multiple_checks(self):
        password = " " * 12  # 12 spaces
        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_password_with_leading_trailing_whitespace_still_validated(self):
        password = "  StrongP@ssw0rd!  "
        status, result = validate_password(password)

        # Whitespace counts toward length and doesn't break complexity checks
        assert status == "ok"
        assert result == {"password": password}

    def test_minimum_valid_password_with_each_requirement_once(self):
        password = "aA1?aaaaaaaa"  # 12 chars: one lower, one upper, one digit/punct
        assert len(password) == 12

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_is_not_mutated_by_function(self):
        original = "StrongP@ssw0rd!"
        password_copy = str(original)

        validate_password(password_copy)

        assert password_copy == original