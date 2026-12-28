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
            # Too short, but has all complexity
            ("Abcdefg1!@", [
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
            ("lowercaseonly", [
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            # Missing lowercase and digit/punctuation
            ("UPPERCASEONLY", [
                "at least one lower case character",
                "at least one digit or punctuation character"
            ]),
            # Missing lowercase and uppercase
            ("123456789012", [
                "at least one lower case character",
                "at least one upper case character"
            ]),
            # All missing except length
            ("-" * 12, [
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
            "ValidPassword123!",
            "Zyxwvutsrqp1!",
            "Abcdefghijk1!",
            "A" * 11 + "b1C",  # 14 chars, meets all requirements
            "A1b" + "x" * 9,   # 12 chars, meets all requirements
            "A1b" + "x" * 69,  # 72 chars, meets all requirements
            "aB1" + "!" * 9,   # 12 chars, meets all requirements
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
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_all_errors(self):
        # Arrange
        password = ""
        # Act
        result = validate_password(password)
        # Assert
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 4

    def test_edge_case_min_length(self):
        # Arrange
        password = "A1b2c3d4e5f6"  # 12 chars, meets all requirements
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_edge_case_max_length(self):
        # Arrange
        password = "A1b" + "x" * 69  # 72 chars, meets all requirements
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_over_max_length(self):
        # Arrange
        password = "A1b" + "x" * 70  # 73 chars
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    @pytest.mark.parametrize(
        "password",
        [
            "A1b2c3d4e5f6",  # 12 chars, valid
            "A1b2c3d4e5f6" * 6,  # 72 chars, valid
        ]
    )
    def test_valid_length_boundaries(self, password):
        # Arrange/Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    @pytest.mark.parametrize(
        "password",
        [
            "A1b2c3d4e5",  # 11 chars, too short
            "A1b2c3d4e5f6" * 6 + "x",  # 73 chars, too long
        ]
    )
    def test_invalid_length_boundaries(self, password):
        # Arrange/Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]