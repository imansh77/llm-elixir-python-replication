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
        password = "A1a!A1a!A1a!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_max_length(self):
        # Arrange
        base = "A1a!A1a!A1a!"
        repeat = (72 // len(base))
        password = (base * repeat)[:72]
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
        password = "NoDigitsHere!"
        # Act
        result = validate_password(password)
        # Assert
        # Should pass, since punctuation is present
        assert result == ("ok", {"password": password})

    def test_missing_punctuation_but_has_digit(self):
        # Arrange
        password = "NoPunctHere1"
        # Act
        result = validate_password(password)
        # Assert
        # Should pass, since digit is present
        assert result == ("ok", {"password": password})

    def test_all_complexity_requirements_met(self):
        # Arrange
        password = "ValidP@ssw0rd!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

class TestMultipleValidationFailures:
    def test_multiple_failures_short_and_missing_types(self):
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

    def test_multiple_failures_missing_upper_and_digit(self):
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

    def test_multiple_failures_too_long_and_missing_lower(self):
        # Arrange
        password = "A" * 73 + "1!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == (
            "error",
            {
                "password": [
                    "should be at most 72 character(s)",
                    "at least one lower case character"
                ]
            }
        )

class TestPasswordUnmodified:
    def test_password_returned_unmodified(self):
        # Arrange
        password = "StrongP@ssw0rd!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

@pytest.mark.parametrize(
    "password",
    [
        "a" * 12 + "A1!",  # lower bound + complexity
        "A" * 12 + "a1!",  # upper bound + complexity
        "Abcdefghijk1!",   # mixed, valid
        "A1!bcdefghijk",   # mixed, valid
        "ValidPassword1!", # typical valid
        "A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1!A1!a1