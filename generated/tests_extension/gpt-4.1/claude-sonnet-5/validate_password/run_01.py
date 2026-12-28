# test_validate_password.py

import pytest
from implementation import validate_password

class TestValidatePassword:
    @pytest.mark.parametrize(
        "invalid_input",
        [None, "", [], {}, 0, 0.0, False],
        ids=[
            "none",
            "empty_string",
            "empty_list",
            "empty_dict",
            "zero_int",
            "zero_float",
            "false_bool"
        ]
    )
    def test_password_blank_or_none(self, invalid_input):
        # Arrange & Act
        result = validate_password(invalid_input)
        # Assert
        assert result == ("error", {"password": ["can't be blank"]})

    @pytest.mark.parametrize(
        "password,expected_errors",
        [
            ("short", ["should be at least 12 character(s)", "at least one upper case character", "at least one digit or punctuation character"]),
            ("lowercaseonly", ["should be at least 12 character(s)", "at least one upper case character", "at least one digit or punctuation character"]),
            ("ALLUPPERCASE", ["should be at least 12 character(s)", "at least one lower case character", "at least one digit or punctuation character"]),
            ("NoDigitsOrPunct", ["at least one digit or punctuation character"]),
            ("nouppercase123!", ["at least one upper case character"]),
            ("NOLOWERCASE123!", ["at least one lower case character"]),
            ("NoDigitsOrPuncts", ["at least one digit or punctuation character"]),
            ("Short1A!", ["should be at least 12 character(s)"]),
            ("", ["can't be blank"]),
        ]
    )
    def test_password_various_invalid(self, password, expected_errors):
        # Arrange & Act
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
            "ValidPassword123!",
            "Abcdefghijk1!",
            "A" * 11 + "a1!",
            "Zyxwvutsrqpo1!",
            "PasswordWith$ymbols1",
            "UPPERlower123!",
            "Mix3dCase!@#",
            "LongEnoughPasswordWith1!"
        ]
    )
    def test_password_valid(self, password):
        # Arrange & Act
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
        # Missing lowercase
        password1 = "NOLOWERCASE123!"
        # Missing uppercase
        password2 = "nouppercase123!"
        # Missing digit/punctuation
        password3 = "NoDigitsOrPuncts"
        # Act
        result1 = validate_password(password1)
        result2 = validate_password(password2)
        result3 = validate_password(password3)
        # Assert
        assert "at least one lower case character" in result1[1]["password"]
        assert "at least one upper case character" in result2[1]["password"]
        assert "at least one digit or punctuation character" in result3[1]["password"]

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

    def test_password_over_72_characters(self):
        # Arrange
        pw_73 = "A1b2c3d4e5f6" * 6 + "A"  # 73 chars
        # Act
        result = validate_password(pw_73)
        # Assert
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]