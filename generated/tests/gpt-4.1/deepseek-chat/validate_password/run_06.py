# test_validate_password.py

import pytest
from implementation import validate_password

class TestValidatePassword:
    @pytest.mark.parametrize(
        "password,expected",
        [
            (None, ("error", {"password": ["can't be blank"]})),
            ("", ("error", {
                "password": [
                    "should be at least 12 character(s)",
                    "at least one lower case character",
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            })),
        ]
    )
    def test_blank_and_none_password(self, password, expected):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        assert result == expected

    @pytest.mark.parametrize(
        "password,expected_errors",
        [
            # Too short, missing all types
            ("short", [
                "should be at least 12 character(s)",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            # Too short, has upper and digit
            ("Short1", [
                "should be at least 12 character(s)"
            ]),
            # Too long
            ("A" * 73, [
                "should be at most 72 character(s)",
                "at least one lower case character",
                "at least one digit or punctuation character"
            ]),
            # No lowercase
            ("PASSWORD123!", [
                "at least one lower case character"
            ]),
            # No uppercase
            ("password123!", [
                "at least one upper case character"
            ]),
            # No digit or punctuation
            ("PasswordOnly", [
                "at least one digit or punctuation character"
            ]),
            # No digit, but has punctuation
            ("Password!Only", []),  # Should be valid
            # No punctuation, but has digit
            ("Password1234", []),  # Should be valid
            # Only digits and punctuation, missing upper and lower
            ("1234567890!@#", [
                "at least one lower case character",
                "at least one upper case character"
            ]),
            # Only lower and digit, missing upper
            ("lowercase1234", [
                "at least one upper case character"
            ]),
            # Only upper and digit, missing lower
            ("UPPERCASE1234", [
                "at least one lower case character"
            ]),
            # Only upper and lower, missing digit/punct
            ("Upperlowercase", [
                "at least one digit or punctuation character"
            ]),
        ]
    )
    def test_various_invalid_passwords(self, password, expected_errors):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        if expected_errors:
            assert result[0] == "error"
            assert "password" in result[1]
            assert sorted(result[1]["password"]) == sorted(expected_errors)
        else:
            assert result[0] == "ok"
            assert result[1] == {"password": password}

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1b2c3d4e5F6",
            "ValidPassword123!",
            "aB1!aB1!aB1!",
            "ZyxwvutsrQ1!",
            "lowerUPPER123!",
            "Abcdefghijk1!",
            "A" * 11 + "b1!",  # 12 chars, meets all
            "A" * 60 + "b1!",  # 63 chars, meets all
            "A" * 70 + "b1!",  # 72 chars, meets all
        ]
    )
    def test_valid_passwords(self, password):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_multiple_errors_returned(self):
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

    def test_all_errors_for_empty_string(self):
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

    def test_maximum_length_boundary(self):
        # Arrange
        password = "A" * 70 + "b1"  # 72 chars, valid
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_above_maximum_length(self):
        # Arrange
        password = "A" * 71 + "b1!"  # 74 chars, too long
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be at most 72 character(s)" in result[1]["password"]

    def test_minimum_length_boundary(self):
        # Arrange
        password = "A" * 10 + "b1"  # 12 chars, valid if has lower, upper, digit
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_unicode_characters(self):
        # Arrange
        password = "ÜnicodeP@ssw0rd"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_with_only_spaces(self):
        # Arrange
        password = " " * 12
        # Act
        result = validate_password(password)
        # Assert
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors