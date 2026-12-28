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
        assert result == (
            "error",
            {"password": [
                "should be at most 72 character(s)"
            ]}
        )

    def test_password_min_length(self):
        # Arrange
        password = "A1a" + "x" * 9  # 12 chars, meets all requirements
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_max_length(self):
        # Arrange
        password = "A1a" + "x" * 69  # 72 chars, meets all requirements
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
            {"password": [
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]}
        )

    def test_missing_all_complexity_requirements(self):
        # Arrange
        password = "aaaaaaaaaaaa"  # 12 lowercase, no upper, no digit/punct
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
            {"password": [
                "should be at least 12 character(s)",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]}
        )

    def test_too_long_and_missing_complexity(self):
        # Arrange
        password = "a" * 73
        # Act
        result = validate_password(password)
        # Assert
        assert result == (
            "error",
            {"password": [
                "should be at most 72 character(s)",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]}
        )

class TestValidPasswords:
    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1b2c3d4e5F6",
            "Zyxwvutsrqp1!",
            "Password1234!",
            "A" * 11 + "a1!",
            "a" * 11 + "A1!",
            "A1!a" + "b" * 8,
            "A1!a" + "b" * 68,  # 72 chars
        ]
    )
    def test_valid_passwords(self, password):
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

class TestEdgeCases:
    def test_password_with_only_required_types(self):
        # Arrange
        password = "Aaaaaaaa1aaa"  # 12 chars, 1 upper, 1 digit, rest lower
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_with_only_punctuation(self):
        # Arrange
        password = "Aaaaaaaa!aaa"  # 12 chars, 1 upper, 1 punct, rest lower
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_with_unicode_characters(self):
        # Arrange
        password = "Àbcdefghijk1A!"  # Contains unicode upper/lower, digit, punct
        # Act
        result = validate_password(password)
        # Assert
        # Unicode upper/lower should be recognized by str.isupper()/islower()
        assert result == ("ok", {"password": password})

    def test_password_with_whitespace(self):
        # Arrange
        password = "A1a bcdefghij"  # 13 chars, includes space
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})