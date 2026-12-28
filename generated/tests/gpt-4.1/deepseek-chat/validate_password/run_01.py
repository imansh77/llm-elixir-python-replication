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
            # No digit, but has punctuation
            ("Password!Only", []),  # Should be valid
            # No punctuation, but has digit
            ("Password1234", []),  # Should be valid
            # Only digits and punctuation, missing upper/lower
            ("123456789012", [
                "at least one lower case character",
                "at least one upper case character"
            ]),
            # Only upper and digits, missing lower
            ("PASSWORD1234", [
                "at least one lower case character"
            ]),
            # Only lower and digits, missing upper
            ("password1234", [
                "at least one upper case character"
            ]),
            # Only upper and lower, missing digit/punct
            ("PasswordOnlys", [
                "at least one digit or punctuation character"
            ]),
        ]
    )
    def test_various_invalid_passwords(self, password, expected_errors):
        # Arrange/Act
        result = validate_password(password)
        # Assert
        if expected_errors:
            assert result[0] == "error"
            assert "password" in result[1]
            for err in expected_errors:
                assert err in result[1]["password"]
        else:
            assert result[0] == "ok"
            assert result[1] == {"password": password}

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1b2c3d4e5F6",
            "ValidPassword123!",
            "Abcdefghijk1!",
            "A" * 11 + "bC1!",
            "Zyxwvutsrqp1A!",
            "aB1!aB1!aB1!",
            "A" * 60 + "b1cD!",
            "PasswordWith72Chars" + "A" * 50 + "1a!",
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
        password = "A" * 71 + "b1"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "ok"
        assert result[1] == {"password": password}

    def test_above_maximum_length(self):
        # Arrange
        password = "A" * 73 + "b1"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be at most 72 character(s)" in result[1]["password"]

    @pytest.mark.parametrize(
        "password,missing_error",
        [
            ("A" * 12, "at least one lower case character"),
            ("a" * 12, "at least one upper case character"),
            ("Abcdefghijkl", "at least one digit or punctuation character"),
        ]
    )
    def test_missing_character_types(self, password, missing_error):
        # Arrange/Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert missing_error in result[1]["password"]