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
        password = "A1a" + "b" * 9  # 12 chars, meets all requirements
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_max_length(self):
        # Arrange
        password = "A" + "a" * 70 + "1"  # 72 chars, meets all requirements
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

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

    def test_missing_all_complexity(self):
        # Arrange
        password = "aaaaaaaaaaaa"  # 12 lowercase, no upper, no digit/punct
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
    def test_multiple_failures_short_and_complexity(self):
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

    def test_multiple_failures_long_and_complexity(self):
        # Arrange
        password = "a" * 73  # 73 lowercase, too long, no upper, no digit/punct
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

    def test_multiple_failures_length_and_all_complexity(self):
        # Arrange
        password = "short"
        # Act
        result = validate_password(password)
        # Assert
        assert "should be at least 12 character(s)" in result[1]["password"]
        assert "at least one upper case character" in result[1]["password"]
        assert "at least one digit or punctuation character" in result[1]["password"]

class TestPasswordUnmodified:
    def test_password_returned_unmodified(self):
        # Arrange
        password = "ValidP@ssword123"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

@pytest.mark.parametrize(
    "password",
    [
        "A" * 12 + "1",  # 13 chars, upper, digit, no lower
        "a" * 12 + "1",  # 13 chars, lower, digit, no upper
        "A" * 12 + "!",  # 13 chars, upper, punct, no lower
        "a" * 12 + "!",  # 13 chars, lower, punct, no upper
    ]
)
def test_edge_cases_missing_one_complexity(password):
    # Act
    result = validate_password(password)
    # Assert
    if password.islower():
        assert result == (
            "error",
            {"password": ["at least one upper case character"]}
        )
    elif password.isupper():
        assert result == (
            "error",
            {"password": ["at least one lower case character"]}
        )
    elif password.isalpha() and password.islower():
        assert result == (
            "error",
            {"password": ["at least one upper case character", "at least one digit or punctuation character"]}
        )
    elif password.isalpha() and password.isupper():
        assert result == (
            "error",
            {"password": ["at least one lower case character", "at least one digit or punctuation character"]}
        )