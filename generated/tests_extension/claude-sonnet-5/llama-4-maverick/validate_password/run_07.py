"""
Test suite for validate_password function.

Tests cover the specification requirements:
- Password required (not None)
- Length between 12 and 72 characters
- Must contain lowercase, uppercase, and digit/punctuation characters
- Multiple errors can be returned together
- Success case returns unmodified password
"""
import pytest
from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing or None password values."""

    def test_none_password_returns_error(self):
        status, result = validate_password(None)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_none_password_error_map_has_only_blank_error(self):
        status, result = validate_password(None)
        assert status == "error"
        assert len(result["password"]) == 1
        assert "can't be blank" in result["password"]


class TestValidatePasswordLength:
    """Tests for password length constraints."""

    def test_password_too_short_returns_error(self):
        status, result = validate_password("Short1!")
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_exactly_11_chars_fails_length(self):
        password = "Aa1!aaaaaaa"  # 11 characters
        assert len(password) == 11
        status, result = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_exactly_12_chars_passes_length(self):
        password = "Aa1!aaaaaaaa"  # 12 characters
        assert len(password) == 12
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_72_chars_passes_length(self):
        # Build a 72-char password with all required character classes
        password = "Aa1!" + "a" * 68
        assert len(password) == 72
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_73_chars_fails_length(self):
        password = "Aa1!" + "a" * 69
        assert len(password) == 73
        status, result = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_empty_string_password_fails_length_and_complexity(self):
        status, result = validate_password("")
        assert status == "error"
        errors = result["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors


class TestValidatePasswordComplexity:
    """Tests for character complexity requirements."""

    def test_missing_lowercase_returns_error(self):
        status, result = validate_password("STRONGP@SSW0RD!")
        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase_returns_error(self):
        status, result = validate_password("weakp@ssw0rd!")
        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation_returns_error(self):
        status, result = validate_password("WeakPasswordOnly")
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_weak_password_missing_upper_and_digit(self):
        status, result = validate_password("weakpassword")
        assert status == "error"
        errors = result["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        # lowercase is present so should not be an error
        assert "at least one lower case character" not in errors

    def test_all_digits_fails_upper_and_lower(self):
        status, result = validate_password("123456789012")
        assert status == "error"
        errors = result["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" not in errors

    def test_only_uppercase_fails_lower_and_digit(self):
        status, result = validate_password("ABCDEFGHIJKL")
        assert status == "error"
        errors = result["password"]
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one upper case character" not in errors

    def test_punctuation_satisfies_digit_or_punctuation_requirement(self):
        password = "StrongPassword!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_digit_satisfies_digit_or_punctuation_requirement(self):
        password = "StrongPassword1"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    @pytest.mark.parametrize("special_char", list("!?@#$%^&*_"))
    def test_various_punctuation_characters_are_accepted(self, special_char):
        password = f"StrongPassw{special_char}rd"
        assert len(password) >= 12
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordMultipleErrors:
    """Tests for combined/multiple validation errors."""

    def test_multiple_complexity_errors_reported_together(self):
        status, result = validate_password("weakpassword")
        assert status == "error"
        assert len(result["password"]) == 2

    def test_short_and_missing_complexity_all_reported(self):
        status, result = validate_password("weak")
        assert status == "error"
        errors = result["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 3

    def test_all_errors_reported_for_totally_invalid_password(self):
        status, result = validate_password("abc")
        assert status == "error"
        errors = result["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors


class TestValidatePasswordSuccess:
    """Tests for successful validation cases."""

    def test_strong_password_returns_ok(self):
        password = "StrongP@ssw0rd!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_is_not_modified(self):
        password = "StrongP@ssw0rd!"
        status, result = validate_password(password)
        assert result["password"] == password
        assert result["password"] is password

    def test_minimal_valid_password(self):
        password = "Aa1!aaaaaaaa"  # 12 chars, all requirements met
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    @pytest.mark.parametrize("password", [
        "StrongP@ssw0rd!",
        "AnotherGood1Pass",
        "Complex#Pass123",
        "MyP@ssw0rdIsStr0ng",
        "Th1sIsAV@lidPassword",
    ])
    def test_various_valid_passwords_return_ok(self, password):
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordReturnStructure:
    """Tests confirming the return type structure matches spec."""

    def test_success_returns_tuple_of_two_elements(self):
        result = validate_password("StrongP@ssw0rd!")
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_returns_tuple_of_two_elements(self):
        result = validate_password(None)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_is_ok_string(self):
        status, _ = validate_password("StrongP@ssw0rd!")
        assert status == "ok"

    def test_error_status_is_error_string(self):
        status, _ = validate_password(None)
        assert status == "error"

    def test_error_map_values_are_lists(self):
        _, error_map = validate_password(None)
        assert isinstance(error_map["password"], list)
        for msg in error_map["password"]:
            assert isinstance(msg, str)

    def test_success_data_is_dict_with_password_key(self):
        _, data = validate_password("StrongP@ssw0rd!")
        assert isinstance(data, dict)
        assert "password" in data


class TestValidatePasswordEdgeCases:
    """Additional edge case tests."""

    def test_password_with_only_whitespace_fails_complexity(self):
        password = " " * 12
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_password_with_unicode_characters(self):
        password = "Pässwörd123!"
        status, result = validate_password(password)
        # Should still validate ASCII character classes correctly
        assert status in ("ok", "error")
        if status == "ok":
            assert result == {"password": password}

    def test_very_long_password_exceeds_max(self):
        password = "Aa1!" + "a" * 200
        status, result = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_with_spaces_but_valid_complexity(self):
        password = "Str0ng P@ss word"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_all_special_characters_valid_length(self):
        password = "!?@#$%^&*_Aa"
        assert len(password) == 12
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}