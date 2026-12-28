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
        # Act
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
            # Missing upper and digit/punct
            ("lowercaseonly", [
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            # Missing lower and digit/punct
            ("UPPERCASEONLY", [
                "at least one lower case character",
                "at least one digit or punctuation character"
            ]),
            # Missing lower and upper
            ("123456789012", [
                "at least one lower case character",
                "at least one upper case character"
            ]),
        ]
    )
    def test_various_invalid_passwords(self, password, expected_errors):
        # Act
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
            "Zyxwvutsrqp9A",
            "A" * 11 + "bC1",  # 14 chars, meets all requirements
            "aB1" + "x" * 9,   # 12 chars, meets all requirements
            "A" * 36 + "b1cD" + "!" * 32,  # 72 chars, meets all requirements
        ]
    )
    def test_valid_passwords(self, password):
        # Act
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
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 4

    def test_maximum_length_boundary(self):
        # Arrange
        password = "A" * 71 + "b1"  # 73 chars, should fail
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be at most 72 character(s)" in result[1]["password"]

        # Now test exactly 72 chars, should pass if all requirements met
        valid_password = "A" * 69 + "b1c"
        result2 = validate_password(valid_password)
        assert result2 == ("ok", {"password": valid_password})

    def test_minimum_length_boundary(self):
        # Arrange
        password = "Abcdefghij1"  # 11 chars, should fail
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

        # Now test exactly 12 chars, should pass if all requirements met
        valid_password = "Abcdefghij1A"
        result2 = validate_password(valid_password)
        assert result2 == ("ok", {"password": valid_password})