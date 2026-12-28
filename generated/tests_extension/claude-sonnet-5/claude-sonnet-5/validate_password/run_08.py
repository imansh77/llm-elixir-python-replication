"""Comprehensive pytest test suite for validate_password function."""

import pytest

from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing or None/empty password inputs."""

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

    def test_non_string_password_returns_error(self):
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


class TestValidatePasswordLength:
    """Tests for password length validation."""

    def test_password_too_short_returns_length_error(self):
        # Arrange
        password = "Sh0rt!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_11_chars_fails(self):
        # Arrange
        password = "Ab1!Ab1!Ab1"  # 11 characters
        assert len(password) == 11

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_12_chars_passes_length_check(self):
        # Arrange
        password = "Ab1!Ab1!Ab1!"  # 12 characters
        assert len(password) == 12

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_72_chars_passes_length_check(self):
        # Arrange
        password = "A" + "b" * 69 + "1!"  # 72 characters total
        assert len(password) == 72

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_73_chars_fails_length_check(self):
        # Arrange
        password = "A" + "b" * 70 + "1!"  # 73 characters total
        assert len(password) == 73

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_very_long_password_fails_length_check(self):
        # Arrange
        password = "A" * 100 + "b1!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for password complexity requirements."""

    def test_missing_lowercase_returns_error(self):
        # Arrange
        password = "STRONGP@SSW0RD!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase_returns_error(self):
        # Arrange
        password = "strongp@ssw0rd!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation_returns_error(self):
        # Arrange
        password = "StrongPasswordOnly"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_weak_password_multiple_missing_types(self):
        # Arrange
        password = "weakpassword"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]

    def test_only_digits_missing_upper_and_lower(self):
        # Arrange
        password = "123456789012"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" not in result["password"]

    def test_only_uppercase_missing_lower_and_digit(self):
        # Arrange
        password = "ABCDEFGHIJKL"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one upper case character" not in result["password"]

    def test_all_complexity_missing_short_password(self):
        # Arrange - only lowercase, too short
        password = "abcde"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors


class TestValidatePasswordSuccess:
    """Tests for successful password validation scenarios."""

    def test_strong_password_returns_ok(self):
        # Arrange
        password = "StrongP@ssw0rd!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_digit_only_no_punctuation(self):
        # Arrange
        password = "Password12345"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_punctuation_only_no_digit(self):
        # Arrange
        password = "Password!@#$%"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_underscore_as_special_char(self):
        # Arrange
        password = "Password_1234"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_value_unmodified(self):
        # Arrange
        password = "UnmodifiedPass123!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result["password"] is password or result["password"] == password


class TestValidatePasswordSpecialCharacters:
    """Tests exercising the specific allowed special character set."""

    @pytest.mark.parametrize(
        "special_char",
        ["!", "?", "@", "#", "$", "%", "^", "&", "*", "_"],
    )
    def test_each_allowed_special_character_satisfies_complexity(self, special_char):
        # Arrange
        password = f"Password{special_char}abc"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_unallowed_special_char_only_fails_digit_punct(self):
        # Arrange - uses a special character not in the allowed set, e.g. "-"
        password = "Password-abc"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_password_with_space_only_fails_digit_punct_requirement(self):
        # Arrange
        password = "Password abc"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]


class TestValidatePasswordReturnStructure:
    """Tests confirming the structure/type of the returned tuple."""

    def test_success_return_is_tuple_of_length_two(self):
        # Arrange
        password = "StrongP@ssw0rd!"

        # Act
        result = validate_password(password)

        # Assert
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_return_is_tuple_of_length_two(self):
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

    def test_error_status_is_error_string(self):
        # Arrange
        password = None

        # Act
        status, _ = validate_password(password)

        # Assert
        assert status == "error"

    def test_error_map_has_password_key_with_list_value(self):
        # Arrange
        password = "short"

        # Act
        _, error_map = validate_password(password)

        # Assert
        assert "password" in error_map
        assert isinstance(error_map["password"], list)
        assert all(isinstance(msg, str) for msg in error_map["password"])

    def test_success_map_has_password_key_with_string_value(self):
        # Arrange
        password = "StrongP@ssw0rd!"

        # Act
        _, ok_map = validate_password(password)

        # Assert
        assert "password" in ok_map
        assert isinstance(ok_map["password"], str)


class TestValidatePasswordBoundaryComplexity:
    """Edge cases combining boundary length with complexity."""

    def test_minimum_length_with_all_requirements_passes(self):
        # Arrange
        password = "Aa1!Aa1!Aa1!"  # 12 chars, has upper, lower, digit, punct
        assert len(password) == 12

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_maximum_length_with_all_requirements_passes(self):
        # Arrange
        password = "Aa1!" * 18  # 72 chars
        assert len(password) == 72

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_short_and_missing_multiple_complexities(self):
        # Arrange
        password = "abc"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 3