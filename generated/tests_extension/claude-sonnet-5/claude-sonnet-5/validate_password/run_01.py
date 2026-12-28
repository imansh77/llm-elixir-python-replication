"""Comprehensive pytest test cases for validate_password implementation."""

import pytest

from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing or None password inputs."""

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


class TestValidatePasswordLength:
    """Tests for password length constraints."""

    def test_password_shorter_than_minimum_length(self):
        # Arrange
        password = "Short1!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_11_characters_fails(self):
        # Arrange
        password = "Aa1!Aa1!Aa1"  # 11 chars

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_12_characters_passes_length_check(self):
        # Arrange
        password = "Aa1!Aa1!Aa1!"  # 12 chars, has lower/upper/digit-punct

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_72_characters_passes(self):
        # Arrange
        password = "Aa1!" * 18  # 72 characters

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_longer_than_72_characters_fails(self):
        # Arrange
        password = "Aa1!" * 19  # 76 characters

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_73_characters_fails(self):
        # Arrange
        password = "A" * 70 + "a1!"  # 73 characters

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for password complexity requirements."""

    def test_missing_lowercase_character(self):
        # Arrange
        password = "ALLUPPER123!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase_character(self):
        # Arrange
        password = "alllowercase123!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation_character(self):
        # Arrange
        password = "NoDigitsOrPunctHere"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_weak_password_multiple_errors(self):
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

    def test_password_with_only_digit_passes_complexity(self):
        # Arrange
        password = "Abcdefghij1k"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_only_punctuation_passes_complexity(self):
        # Arrange
        password = "Abcdefghij!k"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    @pytest.mark.parametrize(
        "punctuation_char",
        ["!", "?", "@", "#", "$", "%", "^", "&", "*", "_"],
    )
    def test_each_allowed_punctuation_character_satisfies_requirement(
        self, punctuation_char
    ):
        # Arrange
        password = f"Abcdefghij{punctuation_char}k"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    @pytest.mark.parametrize("digit_char", [str(d) for d in range(10)])
    def test_each_digit_satisfies_requirement(self, digit_char):
        # Arrange
        password = f"Abcdefghij{digit_char}k"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordSuccess:
    """Tests for successful password validation."""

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
        password = "SomeValidPassw0rd!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result["password"] == password

    def test_minimal_valid_password(self):
        # Arrange
        password = "Aa1aaaaaaaa1"  # exactly 12 chars with all requirements

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordCombinedErrors:
    """Tests for combinations of multiple failing validations."""

    def test_short_password_missing_uppercase_and_digit(self):
        # Arrange
        password = "short"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_all_complexity_errors_and_length_error(self):
        # Arrange
        password = "12345"  # only digits, short

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" not in errors

    def test_only_uppercase_letters_short(self):
        # Arrange
        password = "ABCDE"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one upper case character" not in errors


class TestValidatePasswordReturnType:
    """Tests to verify the correct return structure."""

    def test_returns_tuple_on_success(self):
        # Arrange
        password = "ValidPassw0rd!"

        # Act
        result = validate_password(password)

        # Assert
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_returns_tuple_on_error(self):
        # Arrange
        password = None

        # Act
        result = validate_password(password)

        # Assert
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_map_has_correct_types(self):
        # Arrange
        password = "short"

        # Act
        status, result = validate_password(password)

        # Assert
        assert isinstance(result, dict)
        assert "password" in result
        assert isinstance(result["password"], list)
        assert all(isinstance(msg, str) for msg in result["password"])

    def test_success_map_has_correct_types(self):
        # Arrange
        password = "ValidPassw0rd!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert isinstance(result, dict)
        assert "password" in result
        assert isinstance(result["password"], str)