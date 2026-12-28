# test_validate_password.py

import pytest
from implementation import validate_password

class TestValidatePassword:
    @pytest.mark.parametrize(
        "password,expected",
        [
            (None, ("error", {"password": ["can't be blank"]})),
        ]
    )
    def test_password_none(self, password, expected):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        assert result == expected

    @pytest.mark.parametrize(
        "password,expected",
        [
            ("", ("error", {"password": [
                "should be at least 12 character(s)",
                "at least one lower case character",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]})),
            ("short", ("error", {"password": [
                "should be at least 12 character(s)",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]})),
            ("alllowercasepw", ("error", {"password": [
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]})),
            ("ALLUPPERCASEPW", ("error", {"password": [
                "at least one lower case character",
                "at least one digit or punctuation character"
            ]})),
            ("NoDigitsOrPunct", ("error", {"password": [
                "at least one digit or punctuation character"
            ]})),
            ("nouppercase123!", ("error", {"password": [
                "at least one upper case character"
            ]})),
            ("NOLOWERCASE123!", ("error", {"password": [
                "at least one lower case character"
            ]})),
            ("NoDigitsOrPuncts", ("error", {"password": [
                "at least one digit or punctuation character"
            ]})),
            ("Short1A!", ("error", {"password": [
                "should be at least 12 character(s)"
            ]})),
            ("a" * 73 + "A1!", ("error", {"password": [
                "should be at most 72 character(s)"
            ]})),
        ]
    )
    def test_invalid_passwords(self, password, expected):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        assert result == expected

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1b2c3d4e5f6",
            "Password123!",
            "ValidPassword_1",
            "Zyxwvutsrqpo9876!",
            "A" * 12 + "b1!",
            "aB1!" + "x" * 8,
            "Abcdefghijk1!",
            "A1b2c3d4e5f6g7h8i9j0k!@#",
            "A" * 36 + "b" * 36 + "1",
        ]
    )
    def test_valid_passwords(self, password):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    @pytest.mark.parametrize(
        "password,expected_errors",
        [
            # Multiple errors: too short, missing upper, missing digit/punct
            ("short", [
                "should be at least 12 character(s)",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            # Multiple errors: missing lower, missing digit/punct
            ("ALLUPPERCASEPW", [
                "at least one lower case character",
                "at least one digit or punctuation character"
            ]),
            # Multiple errors: missing upper, missing digit/punct
            ("alllowercasepw", [
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            # Multiple errors: missing lower, missing upper
            ("123456789012", [
                "at least one lower case character",
                "at least one upper case character"
            ]),
            # All errors: empty string
            ("", [
                "should be at least 12 character(s)",
                "at least one lower case character",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
        ]
    )
    def test_multiple_errors(self, password, expected_errors):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "password" in result[1]
        for error in expected_errors:
            assert error in result[1]["password"]

    @pytest.mark.parametrize(
        "password",
        [
            123456789012,  # int
            12.345,        # float
            ["StrongP@ssw0rd!"],  # list
            {"password": "StrongP@ssw0rd!"},  # dict
            True,          # bool
            b"StrongP@ssw0rd!",  # bytes
        ]
    )
    def test_non_string_password(self, password):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "password" in result[1]
        assert "must be a string" in result[1]["password"]

    def test_password_exactly_12_and_72_characters(self):
        # Arrange
        pw_12 = "A1b2c3d4e5f6"
        pw_72 = "A" * 24 + "b" * 24 + "1" * 24  # 72 chars, has upper, lower, digit

        # Act
        result_12 = validate_password(pw_12)
        result_72 = validate_password(pw_72)

        # Assert
        assert result_12 == ("ok", {"password": pw_12})
        assert result_72 == ("ok", {"password": pw_72})

    def test_password_just_over_72_characters(self):
        # Arrange
        pw_73 = "A" * 36 + "b" * 36 + "1"  # 73 chars

        # Act
        result = validate_password(pw_73)

        # Assert
        assert result[0] == "error"
        assert "should be at most 72 character(s)" in result[1]["password"]