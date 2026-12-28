# test_validate_password.py

import pytest
from implementation import validate_password

class TestValidatePassword:
    @pytest.mark.parametrize(
        "password,expected",
        [
            (None, ("error", {"password": ["can't be blank"]})),
        ]
    )
    def test_password_none(self, password, expected):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        assert result == expected

    @pytest.mark.parametrize(
        "password,expected_errors",
        [
            ("", ["should be at least 12 character(s)",
                  "at least one lower case character",
                  "at least one upper case character",
                  "at least one digit or punctuation character"]),
            ("short", ["should be at least 12 character(s)",
                       "at least one upper case character",
                       "at least one digit or punctuation character"]),
            ("alllowercasepw", ["at least one upper case character",
                                "at least one digit or punctuation character"]),
            ("ALLUPPERCASEPW", ["at least one lower case character",
                                "at least one digit or punctuation character"]),
            ("NoDigitsOrPunct", ["at least one digit or punctuation character"]),
            ("nouppercase123!", ["at least one upper case character"]),
            ("NOLOWERCASE123!", ["at least one lower case character"]),
            ("NoDigitsOrPuncts", ["at least one digit or punctuation character"]),
            ("Short1A!", ["should be at least 12 character(s)"]),
        ]
    )
    def test_password_invalid_cases(self, password, expected_errors):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "password" in result[1]
        assert sorted(result[1]["password"]) == sorted(expected_errors)

    def test_password_too_long(self):
        # Arrange
        password = "A" * 73 + "a1!"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1bcdefghijk!",
            "ValidPassword123",
            "Abcdefghij1!",
            "A" * 11 + "a1!",
            "A" * 60 + "a1!",
            "Abcdefghijklmnopqrstuvwxyz1234567890!@#$%^&*_",  # 48 chars, all requirements
            "A1b2c3d4e5f6g7h8i9j0K!@#",  # 24 chars, all requirements
        ]
    )
    def test_password_valid(self, password):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_minimum_length(self):
        # Arrange
        password = "A1bcdefghijk"  # 12 chars, meets all requirements
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_maximum_length(self):
        # Arrange
        password = "A" * 70 + "a1"  # 72 chars, meets all requirements
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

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

    def test_all_errors(self):
        # Arrange
        password = ""
        # Act
        result = validate_password(password)
        # Assert
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    @pytest.mark.parametrize(
        "password,missing_error",
        [
            ("abcdefghijklm", "at least one upper case character"),
            ("ABCDEFGHIJKLM", "at least one lower case character"),
            ("Abcdefghijklm", "at least one digit or punctuation character"),
        ]
    )
    def test_missing_specific_character_type(self, password, missing_error):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert missing_error in result[1]["password"]