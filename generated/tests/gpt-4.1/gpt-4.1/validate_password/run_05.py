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
        # Non-string input (should be treated as blank)
        (123456789012, ("error", {"password": ["can't be blank"]})),
        ([], ("error", {"password": ["can't be blank"]})),
        ({}, ("error", {"password": ["can't be blank"]})),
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
        password = "Short1A!"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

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
    def test_missing_lowercase(self):
        # Arrange
        password = "ABCDEFGHIJKL1!"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]

    def test_missing_uppercase(self):
        # Arrange
        password = "abcdefghijk1!"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "at least one upper case character" in result[1]["password"]

    def test_missing_digit_and_punctuation(self):
        # Arrange
        password = "Abcdefghijkl"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "at least one digit or punctuation character" in result[1]["password"]

    @pytest.mark.parametrize(
        "password",
        [
            "Abcdefghijk1",  # digit
            "Abcdefghijk!",  # punctuation
            "Abcdefghijk@",  # punctuation
            "Abcdefghijk#",  # punctuation
            "Abcdefghijk$",  # punctuation
            "Abcdefghijk%",  # punctuation
            "Abcdefghijk^",  # punctuation
            "Abcdefghijk&",  # punctuation
            "Abcdefghijk*",  # punctuation
            "Abcdefghijk_",  # punctuation
        ]
    )
    def test_accepts_any_valid_digit_or_punctuation(self, password):
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "ok"
        assert result[1] == {"password": password}

class TestMultipleValidationFailures:
    def test_multiple_errors(self):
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
        assert "at least one lower case character" not in errors  # 'short' has lowercase

    def test_all_complexity_errors(self):
        # Arrange
        password = "ABCDEFGHIJKLMN"  # Only uppercase, long enough
        # Act
        result = validate_password(password)
        # Assert
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one upper case character" not in errors

    def test_length_and_complexity_errors(self):
        # Arrange
        password = "abc"  # Too short, only lowercase
        # Act
        result = validate_password(password)
        # Assert
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

class TestValidPasswords:
    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1b2C3d4E5f6",
            "Password123!",
            "ValidPassword_1",
            "Zyxwvutsrqpo9!",
            "A" * 11 + "a1!",  # 14 chars, meets all requirements
            "aA1!aA1!aA1!",    # 12 chars, meets all requirements
            "A" * 60 + "a1!",  # 63 chars, meets all requirements
        ]
    )
    def test_valid_passwords(self, password):
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

class TestEdgeCases:
    def test_password_exactly_12_chars(self):
        # Arrange
        password = "Abcdefg1!xyz"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_exactly_72_chars(self):
        # Arrange
        password = "A" * 60 + "a1!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_just_over_72_chars(self):
        # Arrange
        password = "A" * 70 + "a1!x"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be at most 72 character(s)" in result[1]["password"]