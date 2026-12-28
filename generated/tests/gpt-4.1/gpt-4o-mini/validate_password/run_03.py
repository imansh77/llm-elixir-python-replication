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
        # Arrange/Act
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
            # Too short, has upper and digit, but too short
            ("Short1!", [
                "should be between 12 and 72 character(s)"
            ]),
            # Too long
            ("A" * 73, [
                "should be between 12 and 72 character(s)",
                "at least one lower case character",
                "at least one digit or punctuation character"
            ]),
            # Missing lowercase
            ("PASSWORD123!", [
                "at least one lower case character"
            ]),
            # Missing uppercase
            ("password123!", [
                "at least one upper case character"
            ]),
            # Missing digit/punctuation
            ("PasswordOnly", [
                "at least one digit or punctuation character"
            ]),
            # Missing uppercase and digit/punctuation
            ("weakpassword", [
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            # Missing lowercase and digit/punctuation
            ("PASSWORDONLY", [
                "at least one lower case character",
                "at least one digit or punctuation character"
            ]),
            # Missing lowercase and uppercase
            ("123456789012", [
                "at least one lower case character",
                "at least one upper case character"
            ]),
            # All missing (empty string)
            ("", [
                "should be between 12 and 72 character(s)",
                "at least one lower case character",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
        ]
    )
    def test_invalid_passwords(self, password, expected_errors):
        # Arrange/Act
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
            "My_Secure-Password1",
            "Zyxwvutsrqp0!",
            "A" * 11 + "bC1",  # 14 chars, meets all requirements
            "aB1" + "x" * 9,    # 12 chars, meets all requirements
            "A" * 36 + "b1cD" + "!" * 30,  # 72 chars, meets all requirements
        ]
    )
    def test_valid_passwords(self, password):
        # Arrange/Act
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

    def test_minimum_and_maximum_length_boundaries(self):
        # Arrange
        min_length_password = "A1b2c3d4e5F6"  # 12 chars, valid
        max_length_password = "A" * 70 + "b1"  # 72 chars, valid
        too_short = "A1b2c3d4e5F"  # 11 chars
        too_long = "A" * 73  # 73 chars

        # Act & Assert
        assert validate_password(min_length_password)[0] == "ok"
        assert validate_password(max_length_password)[0] == "ok"
        result_short = validate_password(too_short)
        assert result_short[0] == "error"
        assert "should be between 12 and 72 character(s)" in result_short[1]["password"]
        result_long = validate_password(too_long)
        assert result_long[0] == "error"
        assert "should be between 12 and 72 character(s)" in result_long[1]["password"]

    @pytest.mark.parametrize(
        "password,missing_type_error",
        [
            ("A" * 12, "at least one lower case character"),
            ("a" * 12, "at least one upper case character"),
            ("A" * 6 + "a" * 6, "at least one digit or punctuation character"),
        ]
    )
    def test_missing_character_types(self, password, missing_type_error):
        # Arrange/Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert missing_type_error in result[1]["password"]