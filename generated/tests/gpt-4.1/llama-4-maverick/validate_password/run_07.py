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
            # Too short, missing all complexity
            ("short", [
                "should be between 12 and 72 character(s)",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            # Too short, has upper and digit
            ("Short1", [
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
            # Missing lowercase and digit/punctuation
            ("PASSWORDONLY", [
                "at least one lower case character",
                "at least one digit or punctuation character"
            ]),
            # Missing uppercase and digit/punctuation
            ("passwordonly", [
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            # Missing lowercase and uppercase
            ("123456789012", [
                "at least one lower case character",
                "at least one upper case character"
            ]),
            # All missing except length
            ("!!!!!!!!!!!!", [
                "at least one lower case character",
                "at least one upper case character"
            ]),
        ]
    )
    def test_invalid_passwords(self, password, expected_errors):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "password" in result[1]
        assert sorted(result[1]["password"]) == sorted(expected_errors)

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1b2c3d4e5F6",
            "ValidPassword123",
            "ThisIs@ValidPassword2024",
            "A" * 11 + "bC1!",  # 15 chars, meets all requirements
            "aB1" + "!" * 9,    # 12 chars, meets all requirements
            "Zz9" + "@" * 9,    # 12 chars, meets all requirements
            "a" * 35 + "B1!",   # 39 chars, meets all requirements
            "A" * 35 + "b1!",   # 39 chars, meets all requirements
            "Abcdefghijk1!",    # 13 chars, meets all requirements
            "A1b2c3d4e5f6g7h8i9j0K!@#",  # 25 chars, meets all requirements
            "A" * 71 + "1b",    # 73 chars, but only first 72 considered, so this is invalid, but 72 chars is valid
            "A" * 70 + "1b",    # 72 chars, meets all requirements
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
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_error_messages_are_english_and_precise(self):
        # Arrange
        password = "lowercaseonly"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert all(isinstance(msg, str) for msg in errors)

    @pytest.mark.parametrize(
        "password",
        [
            "A" * 72,  # 72 chars, but only uppercase, should fail lowercase and digit/punct
            "a" * 72,  # 72 chars, only lowercase, should fail uppercase and digit/punct
            "1" * 72,  # 72 chars, only digit, should fail lowercase and uppercase
            "!" * 72,  # 72 chars, only punctuation, should fail lowercase and uppercase
        ]
    )
    def test_edge_case_72_char_passwords(self, password):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "password" in result[1]
        assert isinstance(result[1]["password"], list)
        assert len(result[1]["password"]) >= 1

    def test_minimum_length_with_all_requirements(self):
        # Arrange
        password = "aA1" + "!" * 9  # 12 chars, meets all requirements
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_maximum_length_with_all_requirements(self):
        # Arrange
        password = "A" * 70 + "b1"  # 72 chars, meets all requirements
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_above_maximum_length(self):
        # Arrange
        password = "A" * 71 + "b1"  # 73 chars, should fail
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]