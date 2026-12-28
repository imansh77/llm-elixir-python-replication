# test_validate_password.py

import pytest
from implementation import validate_password

class TestValidatePassword:
    @pytest.mark.parametrize(
        "input_value,expected",
        [
            (None, ("error", {"password": ["can't be blank"]})),
            ("", ("error", {"password": ["can't be blank"]})),
            ([], ("error", {"password": ["can't be blank"]})),
            ({}, ("error", {"password": ["can't be blank"]})),
            (123456789012, ("error", {"password": ["can't be blank"]})),
        ]
    )
    def test_blank_or_none_password(self, input_value, expected):
        # Act
        result = validate_password(input_value)
        # Assert
        assert result == expected

    @pytest.mark.parametrize(
        "password,expected_errors",
        [
            ("short", ["should be at least 12 character(s)", "at least one upper case character", "at least one digit or punctuation character"]),
            ("lowercaseonly", ["should be at least 12 character(s)", "at least one upper case character", "at least one digit or punctuation character"]),
            ("ALLUPPERCASE", ["should be at least 12 character(s)", "at least one lower case character", "at least one digit or punctuation character"]),
            ("NoDigitsOrPunct", ["at least one digit or punctuation character"]),
            ("nouppercase123!", ["at least one upper case character"]),
            ("NOLOWERCASE123!", ["at least one lower case character"]),
            ("Short1A!", ["should be at least 12 character(s)"]),
            ("lowercaseandUPPERCASE", ["at least one digit or punctuation character"]),
            ("123456789012", ["at least one lower case character", "at least one upper case character"]),
            ("lowerUPPER123", []),  # valid
        ]
    )
    def test_password_complexity_and_length(self, password, expected_errors):
        # Act
        result = validate_password(password)
        # Assert
        if expected_errors:
            assert result[0] == "error"
            assert "password" in result[1]
            for err in expected_errors:
                assert err in result[1]["password"]
        else:
            assert result == ("ok", {"password": password})

    def test_password_too_long(self):
        # Arrange
        password = "A1a" * 25  # 75 chars, over 72
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1b2C3d4E5f6",
            "ValidPassword123!",
            "aB1!aB1!aB1!",
            "ZyxwvutsrON9*",
            "A" * 11 + "a1!",
            "a" * 11 + "A1!",
            "A1a" * 24,  # 72 chars, valid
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

    def test_all_character_types_required(self):
        # Arrange
        password = "abcdefghijkL"  # 12 chars, has lower and upper, no digit/punct
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "at least one digit or punctuation character" in result[1]["password"]

    def test_password_exactly_12_and_72_characters(self):
        # Arrange
        pw_12 = "Abcdefghij1!"
        pw_72 = "A1a" * 24  # 72 chars
        # Act
        result_12 = validate_password(pw_12)
        result_72 = validate_password(pw_72)
        # Assert
        assert result_12 == ("ok", {"password": pw_12})
        assert result_72 == ("ok", {"password": pw_72})

    def test_password_over_72_characters(self):
        # Arrange
        pw_73 = "A1a" * 24 + "B"
        # Act
        result = validate_password(pw_73)
        # Assert
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

    @pytest.mark.parametrize(
        "password,missing_type_error",
        [
            ("A" * 12, "at least one lower case character"),
            ("a" * 12, "at least one upper case character"),
            ("Abcdefghijkl", "at least one digit or punctuation character"),
        ]
    )
    def test_missing_character_types(self, password, missing_type_error):
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert missing_type_error in result[1]["password"]