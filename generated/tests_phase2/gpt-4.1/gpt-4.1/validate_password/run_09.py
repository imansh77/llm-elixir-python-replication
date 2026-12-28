# test_validate_password.py

import pytest
from implementation import validate_password

@pytest.mark.parametrize(
    "password,expected",
    [
        # None input
        (None, ("error", {"password": ["can't be blank"]})),
        # Empty string
        ("", ("error", {"password": ["can't be blank"]})),
        # Whitespace string
        ("    ", ("error", {"password": ["can't be blank"]})),
        # Non-string input (should be treated as blank)
        (123456789012, ("error", {"password": ["can't be blank"]})),
    ]
)
def test_blank_and_invalid_type_password(password, expected):
    # Act
    result = validate_password(password)
    # Assert
    assert result == expected

class TestPasswordLength:
    def test_password_too_short(self):
        # Arrange
        password = "Short1A!"  # 8 chars, has all required types
        # Act
        result = validate_password(password)
        # Assert
        assert result == (
            "error",
            {"password": ["should be at least 12 character(s)"]}
        )

    def test_password_too_long(self):
        # Arrange
        password = "A" * 73 + "a1!"  # 76 chars, all required types
        # Act
        result = validate_password(password)
        # Assert
        assert result == (
            "error",
            {"password": ["should be at most 72 character(s)"]}
        )

    def test_password_min_length(self):
        # Arrange
        password = "A1a!A1a!A1a!"  # 12 chars, all required types
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_max_length(self):
        # Arrange
        base = "A1a!" * 18  # 72 chars, all required types
        password = base
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

class TestPasswordComplexity:
    def test_missing_lowercase(self):
        # Arrange
        password = "A1!A1!A1!A1!"  # 12 chars, no lowercase
        # Act
        result = validate_password(password)
        # Assert
        assert result == (
            "error",
            {"password": ["at least one lower case character"]}
        )

    def test_missing_uppercase(self):
        # Arrange
        password = "a1!a1!a1!a1!"  # 12 chars, no uppercase
        # Act
        result = validate_password(password)
        # Assert
        assert result == (
            "error",
            {"password": ["at least one upper case character"]}
        )

    def test_missing_digit_and_punctuation(self):
        # Arrange
        password = "PasswordOnly"  # 12 chars, no digit or punctuation
        # Act
        result = validate_password(password)
        # Assert
        assert result == (
            "error",
            {"password": ["at least one digit or punctuation character"]}
        )

    def test_missing_digit_but_has_punctuation(self):
        # Arrange
        password = "PasswordOnly!"  # 13 chars, has punctuation
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_missing_punctuation_but_has_digit(self):
        # Arrange
        password = "PasswordOnly1"  # 13 chars, has digit
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_all_complexity_requirements_met(self):
        # Arrange
        password = "StrongP@ssw0rd!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

class TestMultipleValidationFailures:
    def test_multiple_failures(self):
        # Arrange
        password = "weakpassword"  # 13 chars, no uppercase, no digit/punct
        # Act
        result = validate_password(password)
        # Assert
        assert result == (
            "error",
            {
                "password": [
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            }
        )

    def test_all_failures(self):
        # Arrange
        password = "short"  # 5 chars, no uppercase, no digit/punct
        # Act
        result = validate_password(password)
        # Assert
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

    def test_length_and_lowercase_missing(self):
        # Arrange
        password = "A1!A1!A1!"  # 9 chars, no lowercase
        # Act
        result = validate_password(password)
        # Assert
        assert result == (
            "error",
            {
                "password": [
                    "should be at least 12 character(s)",
                    "at least one lower case character"
                ]
            }
        )

class TestPasswordUnmodified:
    def test_password_returned_unmodified(self):
        # Arrange
        password = "ValidPassword1!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

@pytest.mark.parametrize(
    "password",
    [
        "a" * 12 + "A1!",  # 15 chars, all required types
        "A" * 11 + "a1!",  # 14 chars, all required types
        "Abcdefghijk1!",   # 13 chars, all required types
        "A1!bcdefghijk",   # 13 chars, all required types
        "A1!a1!a1!a1!a1!", # 16 chars, all required types
    ]
)
def test_various_valid_passwords(password):
    # Act
    result = validate_password(password)
    # Assert
    assert result == ("ok", {"password": password})