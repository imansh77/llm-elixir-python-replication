"""Tests for the validate_password function.

This module contains comprehensive pytest test cases for validating
password strength and presence, as defined in the specification.
"""

import pytest

from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing/None/empty password inputs."""

    def test_none_password_returns_error(self):
        # Arrange
        password = None

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_empty_string_password_returns_error(self):
        # Arrange
        password = ""

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_integer_password_returns_error(self):
        # Arrange
        password = 12345678901234

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_list_password_returns_error(self):
        # Arrange
        password = ["StrongP@ssw0rd!"]

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_dict_password_returns_error(self):
        # Arrange
        password = {"value": "StrongP@ssw0rd!"}

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result == {"password": ["can't be blank"]}


class TestValidatePasswordLength:
    """Tests for length constraints (12 to 72 characters)."""

    def test_password_too_short_returns_length_error(self):
        # Arrange
        password = "Short1!"  # 7 characters

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_11_characters_is_too_short(self):
        # Arrange
        password = "Aa1!Aa1!Aa1"  # 11 characters

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_12_characters_passes_length_check(self):
        # Arrange
        password = "Aa1!Aa1!Aa1!"  # 12 characters, meets all complexity

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_72_characters_passes_length_check(self):
        # Arrange
        password = "Aa1!" * 18  # 72 characters, meets all complexity

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_73_characters_is_too_long(self):
        # Arrange
        password = "Aa1!" * 18 + "X"  # 73 characters

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_very_long_returns_length_error(self):
        # Arrange
        password = "Aa1!" * 100  # 400 characters

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for complexity requirements: lowercase, uppercase, digit/punct."""

    def test_missing_lowercase_returns_error(self):
        # Arrange
        password = "STRONGP@SSW0RD!"  # no lowercase

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase_returns_error(self):
        # Arrange
        password = "strongp@ssw0rd!"  # no uppercase

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation_returns_error(self):
        # Arrange
        password = "StrongPasswordOnly"  # no digit/punctuation

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_weak_password_missing_upper_and_digit(self):
        # Arrange
        password = "weakpassword"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result["password"] == [
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]

    def test_missing_lowercase_and_digit(self):
        # Arrange
        password = "STRONGPASSWORD"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_only_lowercase_letters_fails_multiple_checks(self):
        # Arrange
        password = "onlylowercase"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]

    def test_only_uppercase_letters_fails_multiple_checks(self):
        # Arrange
        password = "ONLYUPPERCASE"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one upper case character" not in result["password"]

    def test_only_digits_fails_multiple_checks(self):
        # Arrange
        password = "123456789012"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" not in result["password"]


class TestValidatePasswordCombinedFailures:
    """Tests for cases where multiple validation rules fail simultaneously."""

    def test_short_and_missing_all_complexity(self):
        # Arrange
        password = "abc"  # too short, no upper, no digit/punct

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result["password"] == [
            "should be at least 12 character(s)",
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]

    def test_short_and_missing_lowercase_and_digit(self):
        # Arrange
        password = "ABC"  # too short, no lower, no digit/punct

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result["password"] == [
            "should be at least 12 character(s)",
            "at least one lower case character",
            "at least one digit or punctuation character",
        ]

    def test_all_complexity_missing_but_correct_length(self):
        # Arrange
        password = "111111111111"  # 12 digits only

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result["password"] == [
            "at least one lower case character",
            "at least one upper case character",
        ]

    def test_single_character_password_fails_everything(self):
        # Arrange
        password = "a"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result["password"] == [
            "should be at least 12 character(s)",
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]


class TestValidatePasswordSuccess:
    """Tests for valid passwords that should return an ok status."""

    def test_strong_password_returns_ok(self):
        # Arrange
        password = "StrongP@ssw0rd!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_valid_password_with_minimum_length_and_all_requirements(self):
        # Arrange
        password = "Abcdefghij1!"  # 12 characters

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_valid_password_using_each_allowed_punctuation_symbol(self):
        # Arrange
        symbols = "!?@#$%^&*_"
        for symbol in symbols:
            password = f"Abcdefghijk{symbol}"  # 12 chars with symbol

            # Act
            status, result = validate_password(password)

            # Assert
            assert status == "ok", f"Failed for symbol: {symbol}"
            assert result == {"password": password}

    def test_valid_password_with_digit_instead_of_punctuation(self):
        # Arrange
        password = "Abcdefghijk1"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_not_modified_on_success(self):
        # Arrange
        password = "StrongP@ssw0rd!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result["password"] is password

    def test_valid_password_with_unicode_characters_and_requirements_met(self):
        # Arrange
        password = "Passwörd123!"  # 12 characters, includes unicode

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_valid_password_with_whitespace_characters(self):
        # Arrange
        password = "Str0ng Pass!"  # includes a space, 12 characters

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordReturnType:
    """Tests to ensure the return type and structure conform to spec."""

    def test_return_value_is_tuple_on_success(self):
        # Arrange
        password = "StrongP@ssw0rd!"

        # Act
        result = validate_password(password)

        # Assert
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_return_value_is_tuple_on_error(self):
        # Arrange
        password = None

        # Act
        result = validate_password(password)

        # Assert
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_map_has_list_of_strings(self):
        # Arrange
        password = "short"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert isinstance(result, dict)
        assert "password" in result
        assert isinstance(result["password"], list)
        assert all(isinstance(msg, str) for msg in result["password"])

    def test_ok_result_has_password_key_with_string_value(self):
        # Arrange
        password = "StrongP@ssw0rd!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert isinstance(result, dict)
        assert "password" in result
        assert isinstance(result["password"], str)


class TestValidatePasswordBoundaryCharacterMix:
    """Tests targeting boundary and mixed character scenarios."""

    def test_password_with_all_requirements_and_extra_special_chars(self):
        # Arrange
        password = "Aa1!@#$%^&*_"  # 12 characters, all requirements met

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_special_char_not_in_allowed_set_but_has_valid_digit(self):
        # Arrange
        # Contains '~' (not in allowed set) but also a digit satisfies rule
        password = "Abcdefghij1~"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_only_disallowed_special_characters_fails_digit_check(self):
        # Arrange
        # '~' is not in the allowed punctuation set, no digit present
        password = "Abcdefghijk~"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]