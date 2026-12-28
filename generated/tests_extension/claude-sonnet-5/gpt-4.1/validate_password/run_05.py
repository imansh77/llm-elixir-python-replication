"""
Comprehensive pytest test suite for validate_password function.

Tests cover:
- Missing/None password
- Empty string password
- Length constraints (too short, too long, boundary values)
- Character complexity requirements (lowercase, uppercase, digit/punctuation)
- Multiple simultaneous validation failures
- Valid password scenarios
- Edge cases and boundary conditions
"""
import pytest
from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing or None password inputs."""

    def test_none_password_returns_error(self):
        status, result = validate_password(None)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_empty_string_password_returns_error(self):
        status, result = validate_password("")
        assert status == "error"
        assert result == {"password": ["can't be blank"]}


class TestValidatePasswordNonStringInputs:
    """Tests for non-string password inputs (defensive checks)."""

    def test_integer_password_returns_error(self):
        status, result = validate_password(12345678901234)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_list_password_returns_error(self):
        status, result = validate_password(["StrongP@ssw0rd!"])
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_dict_password_returns_error(self):
        status, result = validate_password({"password": "StrongP@ssw0rd!"})
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_boolean_password_returns_error(self):
        status, result = validate_password(True)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}


class TestValidatePasswordLength:
    """Tests for password length constraints."""

    def test_password_too_short(self):
        status, result = validate_password("Short1@")
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_11_chars_fails(self):
        password = "Aa1@aaaaaaa"  # 11 characters
        assert len(password) == 11
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_12_chars_passes_length_check(self):
        password = "Aa1@aaaaaaaa"  # 12 characters
        assert len(password) == 12
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_72_chars_passes_length_check(self):
        password = "Aa1@" + "a" * 68  # 72 characters total
        assert len(password) == 72
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_73_chars_fails(self):
        password = "Aa1@" + "a" * 69  # 73 characters total
        assert len(password) == 73
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]

    def test_password_too_long(self):
        password = "Aa1@" + "a" * 100
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]

    def test_very_long_password_only_length_error(self):
        password = "Aa1@" + "a" * 200
        status, result = validate_password(password)
        assert status == "error"
        assert result["password"] == ["should be at most 72 character(s)"]


class TestValidatePasswordComplexity:
    """Tests for password character complexity requirements."""

    def test_missing_lowercase_character(self):
        password = "STRONGP@SSW0RD!"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase_character(self):
        password = "weakpassword1@"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation(self):
        password = "WeakPasswordOnly"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_missing_uppercase_and_digit(self):
        status, result = validate_password("weakpassword")
        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert len(result["password"]) == 2

    def test_only_lowercase_characters(self):
        password = "onlylowercasetext"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_only_uppercase_characters(self):
        password = "ONLYUPPERCASETEXT"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_only_digits(self):
        password = "123456789012"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]

    def test_digit_satisfies_complexity(self):
        password = "Password1234"
        status, result = validate_password(password)
        assert status == "ok"

    def test_punctuation_satisfies_complexity(self):
        password = "Password!!!!"
        status, result = validate_password(password)
        assert status == "ok"

    @pytest.mark.parametrize("punct", ["!", "?", "@", "#", "$", "%", "^", "&", "*", "_"])
    def test_each_allowed_punctuation_satisfies_complexity(self, punct):
        password = f"Password{punct}abc"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordMultipleErrors:
    """Tests for scenarios producing multiple validation errors."""

    def test_short_and_missing_uppercase(self):
        password = "short1@"
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]
        assert "at least one upper case character" in result["password"]

    def test_short_and_missing_all_complexity(self):
        password = "short"
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_all_digits_no_letters_short(self):
        password = "123"
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors

    def test_long_and_missing_complexity(self):
        password = "a" * 80
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        assert "should be at most 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors


class TestValidatePasswordSuccess:
    """Tests for valid password scenarios."""

    def test_strong_password_returns_ok(self):
        password = "StrongP@ssw0rd!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_unmodified_on_success(self):
        password = "MySecureP@ss123"
        status, result = validate_password(password)
        assert status == "ok"
        assert result["password"] == password
        assert result["password"] is password

    def test_minimal_valid_password(self):
        password = "Abcdefghij1!"  # 12 chars, has lower, upper, digit, punct
        assert len(password) == 12
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_spaces_and_valid_complexity(self):
        password = "Valid Pass1@"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_unicode_characters(self):
        password = "ValidPass1@ü"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_long_valid_password(self):
        password = "A" + "a" * 60 + "1@"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordReturnStructure:
    """Tests verifying the shape/structure of the return value."""

    def test_success_returns_tuple(self):
        result = validate_password("StrongP@ssw0rd!")
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_returns_tuple(self):
        result = validate_password(None)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_first_element_is_ok_string(self):
        status, _ = validate_password("StrongP@ssw0rd!")
        assert status == "ok"

    def test_error_first_element_is_error_string(self):
        status, _ = validate_password(None)
        assert status == "error"

    def test_error_map_has_password_key(self):
        _, result = validate_password("short")
        assert "password" in result
        assert isinstance(result["password"], list)
        assert all(isinstance(msg, str) for msg in result["password"])

    def test_success_map_has_password_key(self):
        _, result = validate_password("StrongP@ssw0rd!")
        assert "password" in result
        assert isinstance(result["password"], str)


class TestValidatePasswordEdgeCases:
    """Additional edge case tests."""

    def test_password_all_special_characters_no_letters(self):
        password = "!@#$%^&*_123"
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors

    def test_password_with_disallowed_punctuation_only_no_digit(self):
        # '.' is not in the allowed digit/punctuation set
        password = "Password....."
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_password_exactly_meets_all_requirements_with_underscore(self):
        password = "Abcdefghij_1"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_whitespace_only_password_too_short(self):
        password = "   "
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_with_only_uppercase_and_special_chars(self):
        password = "PASSWORD!@#$"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_case_sensitivity_of_digit_punctuation_check(self):
        # Ensure that letters are not mistakenly counted as digit/punct
        password = "OnlyLettersHere"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]