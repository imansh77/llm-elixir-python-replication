# test_validate_password.py

import pytest
from implementation import validate_password

class TestValidatePassword:
    @pytest.mark.parametrize(
        "input_value,expected",
        [
            (None, ("error", {"password": ["can't be blank"]})),
            ("", ("error", {"password": ["can't be blank"]})),
        ]
    )
    def test_blank_password(self, input_value, expected):
        # Act
        result = validate_password(input_value)
        # Assert
        assert result == expected

    @pytest.mark.parametrize(
        "input_value",
        [
            123456789012,  # int
            12.34,         # float
            [],            # list
            {},            # dict
            object(),      # object
        ]
    )
    def test_non_string_password(self, input_value):
        # Act
        result = validate_password(input_value)
        # Assert
        assert result == ("error", {"password": ["can't be blank"]})

    @pytest.mark.parametrize(
        "password,expected_errors",
        [
            ("short", ["should be at least 12 character(s)",
                       "at least one upper case character",
                       "at least one digit or punctuation character"]),
            ("lowercaseonly", ["should be at least 12 character(s)",
                               "at least one upper case character",
                               "at least one digit or punctuation character"]),
            ("ALLUPPERCASE", ["should be at least 12 character(s)",
                              "at least one lower case character",
                              "at least one digit or punctuation character"]),
            ("NoDigitsOrPunct", ["at least one digit or punctuation character"]),
            ("nouppercase123!", ["at least one upper case character"]),
            ("NOLOWERCASE123!", ["at least one lower case character"]),
            ("NoDigitsOrPuncts", ["at least one digit or punctuation character"]),
            ("Short1A!", ["should be at least 12 character(s)"]),
        ]
    )
    def test_password_fails_various_validations(self, password, expected_errors):
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "password" in result[1]
        for error in expected_errors:
            assert error in result[1]["password"]

    def test_password_too_long(self):
        # Arrange
        password = "A" * 73 + "a1!"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1b2c3d4e5f6",
            "ValidPassword123",
            "LongEnough!A1b2c3d4e5f6g7h8i9j0",
            "UPPERlower123!",
            "aB1!aB1!aB1!",
            "Zyxwvutsrqp1!",
            "PasswordWith_1A",
            "A" * 11 + "a1!",  # 14 chars, meets all requirements
            "a" * 11 + "A1!",  # 14 chars, meets all requirements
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

    def test_all_errors_for_blank(self):
        # Arrange
        password = ""
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("error", {"password": ["can't be blank"]})

    def test_all_errors_for_none(self):
        # Arrange
        password = None
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("error", {"password": ["can't be blank"]})

    def test_password_exactly_12_characters(self):
        # Arrange
        password = "Abcdefg123!@"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_exactly_72_characters(self):
        # Arrange
        # 70 chars + "A1"
        password = "a" * 70 + "A1"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_over_72_characters(self):
        # Arrange
        password = "a" * 71 + "A1b"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

    @pytest.mark.parametrize(
        "password,missing_error",
        [
            ("A" * 12, "at least one lower case character"),
            ("a" * 12, "at least one upper case character"),
            ("Abcdefghijkl", "at least one digit or punctuation character"),
        ]
    )
    def test_missing_character_types(self, password, missing_error):
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert missing_error in result[1]["password"]