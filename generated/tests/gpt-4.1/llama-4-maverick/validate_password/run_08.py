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
            # No uppercase and no digit/punctuation
            ("weakpassword", [
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            # No lowercase and no digit/punctuation
            ("WEAKPASSWORD", [
                "at least one lower case character",
                "at least one digit or punctuation character"
            ]),
            # No lowercase and no uppercase
            ("123456789012", [
                "at least one lower case character",
                "at least one upper case character"
            ]),
            # No lowercase
            ("PASSWORD!@#$", [
                "at least one lower case character"
            ]),
            # No uppercase
            ("password!@#$", [
                "at least one upper case character"
            ]),
            # No digit or punctuation
            ("PasswordLonger", [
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
            "ThisIsAValidPassword_1",
            "UPPERlower123!",
            "aB1!aB1!aB1!",
            "ZyxwvutsrQ1!",
            "A" * 11 + "bC1!",  # 15 chars, meets all requirements
            "aB1!" + "x" * 68,  # 72 chars, meets all requirements
        ]
    )
    def test_valid_passwords(self, password):
        # Arrange/Act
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

    def test_all_errors_for_empty_string(self):
        # Arrange
        password = ""
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 4

    def test_maximum_length(self):
        # Arrange
        password = "A1b" + "x" * 69  # 72 chars, valid
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_above_maximum_length(self):
        # Arrange
        password = "A1b" + "x" * 70  # 73 chars, invalid
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be at most 72 character(s)" in result[1]["password"]

    @pytest.mark.parametrize(
        "password",
        [
            "A1b2c3d4e5F6",  # exactly 12 chars, valid
            "A1b2c3d4e5F6G7h8i9j0K1l2M3n4O5p6Q7r8S9t0U1v2W3x4Y5z6",  # 60+ chars, valid
        ]
    )
    def test_edge_case_lengths(self, password):
        # Arrange/Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})