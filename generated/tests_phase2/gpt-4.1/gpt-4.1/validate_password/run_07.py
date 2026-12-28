# test_validate_password.py

import pytest
from implementation import validate_password

@pytest.mark.parametrize(
    "input_password,expected",
    [
        # None input
        (None, ("error", {"password": ["can't be blank"]})),
        # Empty string
        ("", ("error", {"password": ["can't be blank"]})),
        # Not a string (int)
        (123456789012, ("error", {"password": ["can't be blank"]})),
        # Not a string (list)
        (["StrongP@ssw0rd!"], ("error", {"password": ["can't be blank"]})),
    ]
)
def test_blank_and_invalid_type_password(input_password, expected):
    # Act
    result = validate_password(input_password)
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
        password = "A1a" + "x" * 9  # 12 chars, valid
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_max_length(self):
        # Arrange
        password = "A1a" + "x" * 69  # 72 chars, valid
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

class TestPasswordComplexity:
    def test_missing_uppercase(self):
        # Arrange
        password = "lowercase1!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == (
            "error",
            {"password": ["at least one upper case character"]}
        )

    def test_missing_lowercase(self):
        # Arrange
        password = "UPPERCASE1!"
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

    def test_missing_digit_but_has_punctuation(self):
        # Arrange
        password = "NoDigitBut!Aaa"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_missing_punctuation_but_has_digit(self):
        # Arrange
        password = "NoPunctBut1Aa"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_missing_multiple_requirements(self):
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

    def test_all_complexity_requirements_met(self):
        # Arrange
        password = "StrongP@ssw0rd!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

class TestMultipleFailures:
    def test_blank_and_too_short(self):
        # Arrange
        password = ""
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("error", {"password": ["can't be blank"]})

    def test_too_short_and_missing_complexity(self):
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

    def test_too_long_and_missing_complexity(self):
        # Arrange
        password = "a" * 73
        # Act
        result = validate_password(password)
        # Assert
        assert result == (
            "error",
            {
                "password": [
                    "should be at most 72 character(s)",
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            }
        )

    def test_all_failures(self):
        # Arrange
        password = ""
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("error", {"password": ["can't be blank"]})

class TestPasswordUnmodified:
    def test_password_returned_unmodified(self):
        # Arrange
        password = "Aa1" + "x" * 9
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})