# test_validate_password.py

import pytest
from implementation import validate_password

@pytest.mark.parametrize(
    "input_value,expected",
    [
        (None, ("error", {"password": ["can't be blank"]})),
        ("", ("error", {"password": ["can't be blank"]})),
        (123456, ("error", {"password": ["can't be blank"]})),
        ([], ("error", {"password": ["can't be blank"]})),
        ({}, ("error", {"password": ["can't be blank"]})),
    ]
)
def test_password_blank_or_invalid_type(input_value, expected):
    # Arrange/Act
    result = validate_password(input_value)
    # Assert
    assert result == expected

class TestPasswordLength:
    def test_password_too_short(self):
        # Arrange
        password = "Short1A!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == (
            "error",
            {"password": ["should be at least 12 character(s)"]}
        )

    def test_password_too_long(self):
        # Arrange
        password = "A" * 73 + "a1!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == (
            "error",
            {"password": ["should be at most 72 character(s)"]}
        )

    def test_password_min_length(self):
        # Arrange
        password = "Abcdefghij1!"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "ok"
        assert result[1] == {"password": password}

    def test_password_max_length(self):
        # Arrange
        password = "A" * 71 + "a1"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "ok"
        assert result[1] == {"password": password}

class TestPasswordComplexity:
    def test_missing_uppercase(self):
        # Arrange
        password = "lowercase123!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == (
            "error",
            {"password": ["at least one upper case character"]}
        )

    def test_missing_lowercase(self):
        # Arrange
        password = "UPPERCASE123!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == (
            "error",
            {"password": ["at least one lower case character"]}
        )

    def test_missing_digit_and_punctuation(self):
        # Arrange
        password = "NoDigitsOrPunct"
        # Act
        result = validate_password(password)
        # Assert
        assert result == (
            "error",
            {"password": ["at least one digit or punctuation character"]}
        )

    def test_missing_multiple_complexity(self):
        # Arrange
        password = "weakpassword"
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

    def test_missing_all_complexity(self):
        # Arrange
        password = "aaaaaaaaaaaa"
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

    def test_all_complexity_present(self):
        # Arrange
        password = "ValidPassw0rd!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

class TestMultipleFailures:
    def test_multiple_failures(self):
        # Arrange
        password = "short"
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

    def test_length_and_complexity_failures(self):
        # Arrange
        password = "shortpass"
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

    def test_length_and_uppercase_failure(self):
        # Arrange
        password = "shortpass123!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == (
            "error",
            {
                "password": [
                    "should be at least 12 character(s)",
                    "at least one upper case character"
                ]
            }
        )

class TestValidPasswords:
    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1b2c3d4e5f6",
            "Password123!",
            "Zyxwvutsrqp1!",
            "A" * 12 + "b1!",
            "AbcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#"
        ]
    )
    def test_valid_passwords(self, password):
        # Arrange/Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

class TestEdgeCases:
    def test_password_exactly_12_chars_with_all_requirements(self):
        # Arrange
        password = "A1bcdefghij!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_exactly_72_chars_with_all_requirements(self):
        # Arrange
        password = "A" * 35 + "a" * 35 + "1!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_with_only_allowed_punctuation(self):
        # Arrange
        password = "Abcdefghijk!@#"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_with_unallowed_punctuation(self):
        # Arrange
        password = "Abcdefghijk~`"
        # Act
        result = validate_password(password)
        # Assert
        # Should fail digit/punctuation requirement since ~` are not allowed
        assert result == (
            "error",
            {"password": ["at least one digit or punctuation character"]}
        )