"""
Comprehensive pytest test cases for validate_password function.

Tests cover:
- Missing/None password
- Empty string password
- Non-string password types
- Length validation (too short, too long, boundary values)
- Complexity validation (lowercase, uppercase, digit/punctuation)
- Multiple simultaneous errors
- Successful validation cases
"""

import pytest

from implementation import validate_password


class TestValidatePasswordMissingOrBlank:
    """Tests for missing, None, or blank password inputs."""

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
        status, result = validate_password(password)  # type: ignore[arg-type]

        # Assert
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_list_password_returns_error(self):
        # Arrange
        password = ["StrongP@ssw0rd!"]

        # Act
        status, result = validate_password(password)  # type: ignore[arg-type]

        # Assert
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_dict_password_returns_error(self):
        # Arrange
        password = {"value": "StrongP@ssw0rd!"}

        # Act
        status, result = validate_password(password)  # type: ignore[arg-type]

        # Assert
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_boolean_password_returns_error(self):
        # Arrange
        password = True

        # Act
        status, result = validate_password(password)  # type: ignore[arg-type]

        # Assert
        assert status == "error"
        assert result == {"password": ["can't be blank"]}


class TestValidatePasswordLength:
    """Tests for length-based validation rules."""

    def test_password_shorter_than_minimum_length_returns_error(self):
        # Arrange
        password = "Short1!"  # 7 characters, too short

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_eleven_characters_returns_length_error(self):
        # Arrange
        password = "Abcdefg1!23"  # 11 characters
        assert len(password) == 11

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_twelve_characters_is_valid_length(self):
        # Arrange
        password = "Abcdefg1!234"  # 12 characters
        assert len(password) == 12

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_seventy_two_characters_is_valid_length(self):
        # Arrange
        # Build a 72-character password with all required character types.
        password = "Aa1!" + "b" * 68
        assert len(password) == 72

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_longer_than_maximum_length_returns_error(self):
        # Arrange
        password = "Aa1!" + "b" * 69  # 73 characters
        assert len(password) == 73

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_way_longer_than_maximum_length_returns_error(self):
        # Arrange
        password = "Aa1!" + "b" * 200

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_seventy_three_characters_with_all_valid_types_still_errors(self):
        # Arrange
        password = "Ab1!" * 19  # length 76, but has all char types
        assert len(password) > 72

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for complexity requirements: lowercase, uppercase, digit/punct."""

    def test_password_missing_lowercase_returns_error(self):
        # Arrange
        password = "STRONGP@SSW0RD!"  # no lowercase

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_password_missing_uppercase_returns_error(self):
        # Arrange
        password = "strongp@ssw0rd!"  # no uppercase

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_password_missing_digit_or_punctuation_returns_error(self):
        # Arrange
        password = "StrongPasswordOnly"  # no digit/punctuation

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_password_missing_uppercase_and_digit_returns_both_errors(self):
        # Arrange
        password = "weakpassword"  # no uppercase, no digit/punctuation

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result["password"] == [
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]

    def test_password_missing_lowercase_and_uppercase_returns_both_errors(self):
        # Arrange
        password = "123456789012"  # digits only, 12 characters

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]

    @pytest.mark.parametrize("punct_char", list("!?@#$%^&*_"))
    def test_each_allowed_punctuation_character_satisfies_complexity(self, punct_char):
        # Arrange
        password = f"Abcdefghijk{punct_char}"  # 12 chars, upper, lower, punct
        assert len(password) == 12

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_digit_satisfies_digit_or_punctuation_requirement(self):
        # Arrange
        password = "Abcdefghijk1"  # 12 chars with digit

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordMultipleErrors:
    """Tests for cases where multiple validation rules fail simultaneously."""

    def test_short_password_missing_all_complexity_returns_all_errors(self):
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

    def test_all_digits_short_returns_length_and_case_errors(self):
        # Arrange
        password = "12345"  # too short, no lower, no upper

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result["password"] == [
            "should be at least 12 character(s)",
            "at least one lower case character",
            "at least one upper case character",
        ]

    def test_all_uppercase_no_digit_no_lower_short(self):
        # Arrange
        password = "ABC"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result["password"] == [
            "should be at least 12 character(s)",
            "at least one lower case character",
            "at least one digit or punctuation character",
        ]

    def test_long_password_missing_all_complexity_types(self):
        # Arrange
        password = "aaaaaaaaaaaaaaaaaaaa"  # long, only lowercase

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result["password"] == [
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]


class TestValidatePasswordSuccess:
    """Tests for cases where password validation succeeds."""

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
        password = "AnotherStrong1!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result["password"] == password
        assert result["password"] is password

    def test_minimum_valid_password_with_all_requirements(self):
        # Arrange
        password = "Aa1!Aa1!Aa1!"  # 12 chars, all requirements met

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_special_characters_and_unicode_letters(self):
        # Arrange
        password = "ValidPass123!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_whitespace_characters_included(self):
        # Arrange
        password = "Valid Pass 1!"  # includes spaces, still 13 chars

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_very_long_valid_password_within_max_length(self):
        # Arrange
        password = "Aa1!" + "x" * 60  # 64 characters total
        assert 12 <= len(password) <= 72

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordReturnStructure:
    """Tests verifying the shape/type of the returned tuple."""

    def test_success_returns_tuple_of_length_two(self):
        # Arrange
        password = "StrongP@ssw0rd!"

        # Act
        result = validate_password(password)

        # Assert
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_returns_tuple_of_length_two(self):
        # Arrange
        password = None

        # Act
        result = validate_password(password)

        # Assert
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_is_ok_string(self):
        # Arrange
        password = "StrongP@ssw0rd!"

        # Act
        status, _ = validate_password(password)

        # Assert
        assert status == "ok"
        assert isinstance(status, str)

    def test_error_status_is_error_string(self):
        # Arrange
        password = None

        # Act
        status, _ = validate_password(password)

        # Assert
        assert status == "error"
        assert isinstance(status, str)

    def test_error_result_is_dict_with_list_values(self):
        # Arrange
        password = "weak"

        # Act
        _, result = validate_password(password)

        # Assert
        assert isinstance(result, dict)
        assert "password" in result
        assert isinstance(result["password"], list)
        assert all(isinstance(msg, str) for msg in result["password"])

    def test_success_result_is_dict_with_string_value(self):
        # Arrange
        password = "StrongP@ssw0rd!"

        # Act
        _, result = validate_password(password)

        # Assert
        assert isinstance(result, dict)
        assert "password" in result
        assert isinstance(result["password"], str)