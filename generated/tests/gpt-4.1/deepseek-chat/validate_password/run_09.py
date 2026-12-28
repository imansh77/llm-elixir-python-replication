# test_validate_password.py

import pytest
from implementation import validate_password

class TestValidatePassword:
    @pytest.mark.parametrize(
        "password,expected_errors",
        [
            (None, ["can't be blank"]),
            ("", [
                "should be at least 12 character(s)",
                "at least one lower case character",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            ("short", [
                "should be at least 12 character(s)",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            ("alllowercasepw", [
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            ("ALLUPPERCASEPW", [
                "at least one lower case character",
                "at least one digit or punctuation character"
            ]),
            ("NoDigitsOrPunct", [
                "at least one digit or punctuation character"
            ]),
            ("nouppercase123!", [
                "at least one upper case character"
            ]),
            ("NOLOWERCASE123!", [
                "at least one lower case character"
            ]),
            ("NoDigitsOrPuncts", [
                "at least one digit or punctuation character"
            ]),
            ("Short1!", [
                "should be at least 12 character(s)",
                "at least one upper case character"
            ]),
            ("lowerUPPER", [
                "should be at least 12 character(s)",
                "at least one digit or punctuation character"
            ]),
            ("lowerUPPER123", [
                "should be at least 12 character(s)"
            ]),
            ("lowerUPPER!@#", [
                "should be at least 12 character(s)"
            ]),
        ]
    )
    def test_invalid_passwords(self, password, expected_errors):
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "password" in result[1]
        for error in expected_errors:
            assert error in result[1]["password"]
        # Ensure no unexpected errors
        assert set(result[1]["password"]) == set(expected_errors)

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "Abcdefghijk1!",
            "A1b2c3d4e5f6g7h8i9j0K!",
            "ValidPassword123",
            "UPPERlower123!",
            "aB1!aB1!aB1!",
            "A" * 11 + "b1!",  # 14 chars, meets all requirements
            "A" * 36 + "b1!" + "c" * 32,  # 72 chars, meets all requirements
        ]
    )
    def test_valid_passwords(self, password):
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_too_long(self):
        # Arrange
        password = "A" * 73 + "b1!"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "password" in result[1]
        assert "should be at most 72 character(s)" in result[1]["password"]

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

    @pytest.mark.parametrize(
        "password,missing_type_error",
        [
            ("alllowercasepassword", "at least one upper case character"),
            ("ALLUPPERCASEPASSWORD", "at least one lower case character"),
            ("NoDigitsOrPuncts", "at least one digit or punctuation character"),
        ]
    )
    def test_missing_character_types(self, password, missing_type_error):
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert missing_type_error in result[1]["password"]

    def test_password_exactly_12_characters(self):
        # Arrange
        password = "Abcdefg123!@"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_exactly_72_characters(self):
        # Arrange
        password = "A" * 35 + "b" * 35 + "1!"
        # Ensure length is 72
        password = password[:72]
        # Add at least one upper, one lower, one digit/punct
        password = "A" + "b" + "1" + "!" + password[4:]
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_with_only_required_types(self):
        # Arrange
        password = "A" * 11 + "b1!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_blank_string(self):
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