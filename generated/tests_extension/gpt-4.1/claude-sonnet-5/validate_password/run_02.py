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
        # Arrange & Act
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
        # Arrange & Act
        result = validate_password(input_value)
        # Assert
        assert result == ("error", {"password": ["can't be blank"]})

    @pytest.mark.parametrize(
        "password,expected_errors",
        [
            ("short", ["should be at least 12 character(s)", "at least one upper case character", "at least one digit or punctuation character"]),
            ("alllowercasepw", ["at least one upper case character", "at least one digit or punctuation character"]),
            ("ALLUPPERCASEPW", ["at least one lower case character", "at least one digit or punctuation character"]),
            ("NoDigitsOrPunct", ["at least one digit or punctuation character"]),
            ("nouppercase123!", ["at least one upper case character"]),
            ("NOLOWERCASE123!", ["at least one lower case character"]),
            ("Short1A!", ["should be at least 12 character(s)"]),
            ("lowerUPPER", ["should be at least 12 character(s)", "at least one digit or punctuation character"]),
            ("lowerUPPER123", ["should be at least 12 character(s)"]),
            ("lowerUPPER!@#", ["should be at least 12 character(s)"]),
        ]
    )
    def test_invalid_passwords(self, password, expected_errors):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "password" in result[1]
        # All expected errors are present (order may vary)
        for err in expected_errors:
            assert err in result[1]["password"]
        # No unexpected errors
        assert set(result[1]["password"]) == set(expected_errors)

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1b2c3d4e5f6",
            "ValidPassword123",
            "LongEnoughPasswordWith1!",
            "UPPERlower123456",
            "aB1!aB1!aB1!",
            "Zyxwvutsrqp1!",
            "PasswordWith_123",
            "ThisIsAValidPassword_1",
            "A" * 11 + "b1!",  # 14 chars, meets all requirements
        ]
    )
    def test_valid_passwords(self, password):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_too_long(self):
        # Arrange
        password = "A1b" * 25  # 75 chars, over the 72-char limit
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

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
        # Arrange & Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert missing_type_error in result[1]["password"]

    def test_password_exactly_12_and_72_characters(self):
        # Arrange
        pw_12 = "A1b2c3d4e5f6"  # 12 chars, meets all requirements
        pw_72 = "A1b2c3d4e5f6" * 6  # 12*6=72 chars, meets all requirements
        # Act
        result_12 = validate_password(pw_12)
        result_72 = validate_password(pw_72)
        # Assert
        assert result_12 == ("ok", {"password": pw_12})
        assert result_72 == ("ok", {"password": pw_72})

    def test_password_just_below_and_above_length_limits(self):
        # Arrange
        pw_11 = "A1b2c3d4e5f"  # 11 chars
        pw_73 = "A1b2c3d4e5f6" * 6 + "A"  # 73 chars
        # Act
        result_11 = validate_password(pw_11)
        result_73 = validate_password(pw_73)
        # Assert
        assert result_11[0] == "error"
        assert "should be at least 12 character(s)" in result_11[1]["password"]
        assert result_73[0] == "error"
        assert "should be at least 12 character(s)" in result_73[1]["password"]