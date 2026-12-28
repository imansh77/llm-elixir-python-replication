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
                    "should be between 12 and 72 character(s)",
                    "at least one lower case character",
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            })),
            (123456789012, ("error", {"password": ["must be a string"]})),
        ]
    )
    def test_blank_and_invalid_type(self, password, expected):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        assert result == expected

    @pytest.mark.parametrize(
        "password,expected_errors",
        [
            # Too short, missing all complexity
            ("short", [
                "should be between 12 and 72 character(s)",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            # Too short, but has all complexity
            ("Abcdefg1!@#", [
                "should be between 12 and 72 character(s)"
            ]),
            # Too long
            ("A" * 73, [
                "should be between 12 and 72 character(s)",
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
            # No uppercase, no digit/punctuation
            ("weakpassword", [
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            # No lowercase, no digit/punctuation
            ("WEAKPASSWORD", [
                "at least one lower case character",
                "at least one digit or punctuation character"
            ]),
            # No lowercase, no uppercase
            ("123456789012", [
                "at least one lower case character",
                "at least one upper case character"
            ]),
            # No lowercase
            ("PASSWORD!@#$%^&*", [
                "at least one lower case character"
            ]),
            # No uppercase
            ("password!@#$%^&*", [
                "at least one upper case character"
            ]),
            # No digit or punctuation
            ("PasswordPassword", [
                "at least one digit or punctuation character"
            ]),
        ]
    )
    def test_invalid_passwords(self, password, expected_errors):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "password" in result[1]
        for error in expected_errors:
            assert error in result[1]["password"]
        # No unexpected errors
        assert set(result[1]["password"]) == set(expected_errors)

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1b2c3d4e5F6",
            "ValidPassword123",
            "Abcdefghijk1!",
            "Zyxwvutsrqp9*",
            "A" * 11 + "bC1",  # 14 chars, meets all requirements
            "aB1" + "x" * 9,   # 12 chars, meets all requirements
            "A1b" + "!" * 9,   # 12 chars, meets all requirements
            "A1b" + "!" * 69,  # 72 chars, meets all requirements
        ]
    )
    def test_valid_passwords(self, password):
        # Arrange & Act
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
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_minimum_and_maximum_length(self):
        # Arrange
        min_length_password = "A1b" + "x" * 9  # 12 chars
        max_length_password = "A1b" + "x" * 69  # 72 chars
        # Act
        result_min = validate_password(min_length_password)
        result_max = validate_password(max_length_password)
        # Assert
        assert result_min == ("ok", {"password": min_length_password})
        assert result_max == ("ok", {"password": max_length_password})

    @pytest.mark.parametrize(
        "password",
        [
            "A1b" + "x" * 70,  # 73 chars, too long
            "A1b" + "x" * 100, # 103 chars, too long
        ]
    )
    def test_too_long_password(self, password):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    def test_error_messages_are_precise(self):
        # Arrange
        password = "abcdefghijk"  # 11 chars, only lowercase
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 3