"""
Comprehensive pytest test suite for validate_password function.

The implementation under test is located in `implementation.py`.
"""

import pytest

from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing or None password values."""

    def test_none_password_returns_error(self):
        # Arrange
        password = None

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_none_password_error_structure(self):
        # Arrange
        password = None

        # Act
        status, result = validate_password(password)

        # Assert
        assert isinstance(result, dict)
        assert "password" in result
        assert isinstance(result["password"], list)
        assert all(isinstance(msg, str) for msg in result["password"])


class TestValidatePasswordNonString:
    """Tests for non-string password inputs."""

    def test_integer_password_returns_error(self):
        # Arrange
        password = 123456789012

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result == {"password": ["must be a string"]}

    def test_list_password_returns_error(self):
        # Arrange
        password = ["StrongP@ssw0rd!"]

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result == {"password": ["must be a string"]}

    def test_dict_password_returns_error(self):
        # Arrange
        password = {"value": "StrongP@ssw0rd!"}

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result == {"password": ["must be a string"]}

    def test_float_password_returns_error(self):
        # Arrange
        password = 12345.6789

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result == {"password": ["must be a string"]}

    def test_bool_password_returns_error(self):
        # Arrange
        password = True

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result == {"password": ["must be a string"]}


class TestValidatePasswordLength:
    """Tests for password length constraints."""

    def test_password_too_short_returns_length_error(self):
        # Arrange
        password = "Sh0rt!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_exactly_11_chars_fails(self):
        # Arrange
        password = "Ab1@Ab1@Ab1"  # 11 characters
        assert len(password) == 11

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_exactly_12_chars_passes_length_check(self):
        # Arrange
        password = "Ab1@Ab1@Ab1@"  # 12 characters
        assert len(password) == 12

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_72_chars_passes_length_check(self):
        # Arrange
        password = "Ab1@" * 18  # 72 characters
        assert len(password) == 72

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_73_chars_fails(self):
        # Arrange
        password = "Ab1@" * 18 + "X"  # 73 characters
        assert len(password) == 73

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_empty_string_password_fails_multiple_checks(self):
        # Arrange
        password = ""

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_very_long_password_fails(self):
        # Arrange
        password = "Ab1@" * 100  # 400 characters

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for password complexity requirements."""

    def test_missing_lowercase_returns_error(self):
        # Arrange
        password = "STRONGP@SSW0RD"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase_returns_error(self):
        # Arrange
        password = "weakpassword123"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation_returns_error(self):
        # Arrange
        password = "WeakPasswordOnly"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_no_uppercase_no_digit_returns_two_errors(self):
        # Arrange
        password = "weakpassword"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert len(result["password"]) == 2

    def test_only_uppercase_letters(self):
        # Arrange
        password = "ALLUPPERCASELETTERS"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_only_lowercase_letters(self):
        # Arrange
        password = "alllowercaseletters"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_only_digits(self):
        # Arrange
        password = "123456789012"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]

    def test_all_complexity_missing_only_length_ok(self):
        # Arrange
        password = "            "  # 12 spaces, meets length only

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "should be between 12 and 72 character(s)" not in result["password"]


class TestValidatePasswordSpecialCharacters:
    """Tests to verify various punctuation and digit characters satisfy the requirement."""

    @pytest.mark.parametrize(
        "special_char",
        list("!?@#$%^&*_0123456789"),
    )
    def test_each_allowed_special_char_satisfies_requirement(self, special_char):
        # Arrange
        password = f"ValidPassword{special_char}"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_unsupported_special_character_does_not_satisfy_requirement(self):
        # Arrange - password with only unsupported special chars, no digit/punctuation match
        password = "ValidPassword~~~"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]


class TestValidatePasswordSuccess:
    """Tests for valid, strong passwords."""

    def test_strong_password_returns_ok(self):
        # Arrange
        password = "StrongP@ssw0rd!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_unmodified_on_success(self):
        # Arrange
        password = "AnotherStr0ng!Pass"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result["password"] == password
        assert result["password"] is password

    def test_minimum_valid_password(self):
        # Arrange
        password = "Aa1!Aa1!Aa1!"  # 12 chars, all requirements met
        assert len(password) == 12

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_maximum_valid_password(self):
        # Arrange
        password = "Aa1!" * 18  # 72 chars
        assert len(password) == 72

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_unicode_characters_still_validates(self):
        # Arrange
        password = "StrongP@ssw0rd!ñ"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_spaces_and_valid_complexity(self):
        # Arrange
        password = "Strong P@ss 0rd!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordReturnStructure:
    """Tests to verify the overall structure and type of return values."""

    def test_return_type_is_tuple(self):
        # Arrange
        password = "StrongP@ssw0rd!"

        # Act
        result = validate_password(password)

        # Assert
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_ok_status_string_value(self):
        # Arrange
        password = "StrongP@ssw0rd!"

        # Act
        status, _ = validate_password(password)

        # Assert
        assert status == "ok"
        assert isinstance(status, str)

    def test_error_status_string_value(self):
        # Arrange
        password = None

        # Act
        status, _ = validate_password(password)

        # Assert
        assert status == "error"
        assert isinstance(status, str)

    def test_success_data_is_dict_with_password_key(self):
        # Arrange
        password = "StrongP@ssw0rd!"

        # Act
        _, data = validate_password(password)

        # Assert
        assert isinstance(data, dict)
        assert list(data.keys()) == ["password"]

    def test_error_data_is_dict_with_password_key_list_value(self):
        # Arrange
        password = "short"

        # Act
        _, data = validate_password(password)

        # Assert
        assert isinstance(data, dict)
        assert "password" in data
        assert isinstance(data["password"], list)
        assert all(isinstance(item, str) for item in data["password"])


class TestValidatePasswordMultipleErrors:
    """Tests to check that multiple validation errors are combined correctly."""

    def test_short_and_no_uppercase_and_no_digit(self):
        # Arrange
        password = "short"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        errors = result["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 3

    def test_all_four_errors_simultaneously(self):
        # Arrange - empty string triggers length + all complexity failures
        password = ""

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        errors = result["password"]
        assert len(errors) == 4
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_error_order_matches_implementation(self):
        # Arrange
        password = ""

        # Act
        status, result = validate_password(password)

        # Assert - verify the order in which errors are appended
        expected_order = [
            "should be between 12 and 72 character(s)",
            "at least one lower case character",
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]
        assert result["password"] == expected_order


class TestValidatePasswordEdgeCases:
    """Additional edge case tests."""

    def test_password_with_only_whitespace_of_valid_length(self):
        # Arrange
        password = " " * 12

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_password_with_all_requirements_and_extra_special_chars(self):
        # Arrange
        password = "Az1!@#$%^&*_Az"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_case_sensitivity_lowercase_uppercase_distinct(self):
        # Arrange
        password = "aA1!aA1!aA1!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_numeric_string_as_password_too_short(self):
        # Arrange
        password = "123456789"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]

    def test_password_with_tab_and_newline_characters(self):
        # Arrange
        password = "Strong\tP@ss\n0rd!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}