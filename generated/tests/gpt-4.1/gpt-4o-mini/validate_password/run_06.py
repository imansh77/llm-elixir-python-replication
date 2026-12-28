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
            ("Abcdefg123!@", [
                "should be between 12 and 72 character(s)"
            ]),
            # Too long
            ("A" * 73, [
                "should be between 12 and 72 character(s)",
                "at least one lower case character",
                "at least one digit or punctuation character"
            ]),
            # No lowercase
            ("PASSWORD1234!", [
                "at least one lower case character"
            ]),
            # No uppercase
            ("password1234!", [
                "at least one upper case character"
            ]),
            # No digit or punctuation
            ("PasswordOnly", [
                "at least one digit or punctuation character"
            ]),
            # No digit, but has punctuation
            ("Password!@#$%^", []),  # Should be valid
            # No punctuation, but has digit
            ("Password123456", []),  # Should be valid
            # Only digits and punctuation, missing upper and lower
            ("1234567890!@#", [
                "at least one lower case character",
                "at least one upper case character"
            ]),
            # Only upper and lower, missing digit/punct
            ("PasswordOnlys", [
                "at least one digit or punctuation character"
            ]),
            # All missing except length
            ("abcdefghijklm", [
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            # All missing except length and upper
            ("ABCDEFGHIJKLM", [
                "at least one lower case character",
                "at least one digit or punctuation character"
            ]),
            # All missing except length and digit
            ("123456789012", [
                "at least one lower case character",
                "at least one upper case character"
            ]),
        ]
    )
    def test_complexity_and_length_errors(self, password, expected_errors):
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
            "Abcdefghijk1!",
            "A1b2C3d4E5f6",
            "ValidPassword123",
            "UPPERlower123!",
            "aB1!aB1!aB1!",
            "Zyxwvutsrqp1!",
            "QwertyUiop12#",
            "LongPasswordWithUpper1!",
            "A" * 11 + "b1!",  # 14 chars, valid
            "A" * 60 + "b1!",  # 63 chars, valid
            "A" * 70 + "b1!",  # 73 chars, too long (should fail)
        ]
    )
    def test_valid_passwords(self, password):
        # Arrange/Act
        result = validate_password(password)
        # Assert
        if len(password) > 72:
            assert result[0] == "error"
            assert "should be between 12 and 72 character(s)" in result[1]["password"]
        else:
            assert result == ("ok", {"password": password})

    def test_multiple_errors_accumulate(self):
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

    def test_all_errors_for_empty_string(self):
        # Arrange
        password = ""
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_error_map_structure(self):
        # Arrange
        password = "password"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        error_map = result[1]
        assert isinstance(error_map, dict)
        assert "password" in error_map
        assert isinstance(error_map["password"], list)
        assert all(isinstance(msg, str) for msg in error_map["password"])