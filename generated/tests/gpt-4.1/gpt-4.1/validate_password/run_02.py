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
        # Non-string input (should be treated as blank)
        (123456789012, ("error", {"password": ["can't be blank"]})),
        ([], ("error", {"password": ["can't be blank"]})),
        ({}, ("error", {"password": ["can't be blank"]})),
    ]
)
def test_blank_and_invalid_type_passwords(input_password, expected):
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
            {"password": [
                "should be at least 12 character(s)"
            ]}
        )

    def test_password_too_long(self):
        # Arrange
        password = "A" * 73 + "a1!"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be at most 72 character(s)" in result[1]["password"]

    def test_password_min_length(self):
        # Arrange
        password = "A1a!A1a!A1a!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_max_length(self):
        # Arrange
        # 72 characters, includes all required types
        password = "A" + "a" * 69 + "1!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

class TestPasswordComplexity:
    def test_missing_lowercase(self):
        # Arrange
        password = "A1!A1!A1!A1!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == (
            "error",
            {"password": ["at least one lower case character"]}
        )

    def test_missing_uppercase(self):
        # Arrange
        password = "a1!a1!a1!a1!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == (
            "error",
            {"password": ["at least one upper case character"]}
        )

    def test_missing_digit_and_punctuation(self):
        # Arrange
        password = "PasswordOnly"
        # Act
        result = validate_password(password)
        # Assert
        assert result == (
            "error",
            {"password": ["at least one digit or punctuation character"]}
        )

    def test_missing_digit_but_has_punctuation(self):
        # Arrange
        password = "PasswordOnly!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_missing_punctuation_but_has_digit(self):
        # Arrange
        password = "PasswordOnly1"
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
            {"password": [
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]}
        )

    def test_all_complexity_requirements_met(self):
        # Arrange
        password = "StrongP@ssw0rd!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

class TestMultipleFailures:
    def test_multiple_errors_short_and_missing_types(self):
        # Arrange
        password = "short"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_multiple_errors_long_and_missing_types(self):
        # Arrange
        password = "a" * 73
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at most 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_all_errors(self):
        # Arrange
        password = ""
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("error", {"password": ["can't be blank"]})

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
        "A1a!A1a!A1a!",  # exactly 12 chars, all requirements
        "Zz9!Zz9!Zz9!Zz9!Zz9!Zz9!Zz9!Zz9!Zz9!Zz9!Zz9!Zz9!Zz9!Zz9!Zz9!Zz9!Zz9!Zz9!",  # long, all requirements
        "aA1!aA1!aA1!aA1!aA1!aA1!aA1!aA1!aA1!aA1!aA1!aA1!",  # 48 chars, all requirements
    ]
)
def test_valid_passwords(password):
    # Act
    result = validate_password(password)
    # Assert
    assert result == ("ok", {"password": password})