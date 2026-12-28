# test_validate_password.py

import pytest
from implementation import validate_password

class TestValidatePassword:
    @pytest.mark.parametrize(
        "password,expected_errors",
        [
            (None, ["can't be blank"]),
            ("", [
                "should be between 12 and 72 character(s)",
                "at least one lower case character",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            ("short", [
                "should be between 12 and 72 character(s)",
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
            ("Short1A!", [
                "should be between 12 and 72 character(s)"
            ]),
            ("lowerUPPER", [
                "should be between 12 and 72 character(s)",
                "at least one digit or punctuation character"
            ]),
            ("lowerUPPER12345678901234567890123456789012345678901234567890123456789012345678901234567890", [
                "should be between 12 and 72 character(s)"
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
            "A1b2c3d4e5f6",
            "ValidPassword123",
            "LongEnoughPasswordWith1!",
            "A" * 11 + "b1C!",  # 12 chars, meets all requirements
            "aB1" + "x" * 9,    # 12 chars, meets all requirements
            "A" * 36 + "b1c!" + "D" * 32,  # 73 chars, should fail, but 72 chars is ok
            "A" * 35 + "b1c!" + "D" * 31,  # 72 chars, should pass
            "Abcdefghijk1!",  # 13 chars, meets all requirements
        ]
    )
    def test_valid_passwords(self, password):
        # Arrange
        if len(password) > 72:
            pytest.skip("Password exceeds max length, not a valid case for this test.")
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_exactly_12_and_72_characters(self):
        # Arrange
        pw_12 = "A1b2c3d4e5f6"  # 12 chars, meets all requirements
        pw_72 = "A1b2c3d4e5f6" + "x" * 60  # 12 + 60 = 72 chars, meets all requirements
        # Act & Assert
        assert validate_password(pw_12) == ("ok", {"password": pw_12})
        assert validate_password(pw_72) == ("ok", {"password": pw_72})

    def test_password_too_long(self):
        # Arrange
        pw_73 = "A1b2c3d4e5f6" + "x" * 61  # 12 + 61 = 73 chars
        # Act
        result = validate_password(pw_73)
        # Assert
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    def test_multiple_errors_returned(self):
        # Arrange
        password = "short"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]
        assert "at least one upper case character" in result[1]["password"]
        assert "at least one digit or punctuation character" in result[1]["password"]

    @pytest.mark.parametrize(
        "password,missing_type_error",
        [
            ("alllowercasepw1!", "at least one upper case character"),
            ("ALLUPPERCASEPW1!", "at least one lower case character"),
            ("NoDigitsOrPunct", "at least one digit or punctuation character"),
        ]
    )
    def test_missing_character_types(self, password, missing_type_error):
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert missing_type_error in result[1]["password"]

    def test_blank_string(self):
        # Arrange
        password = ""
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "can't be blank" not in result[1]["password"]
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    def test_password_with_only_required_types(self):
        # Arrange
        password = "A" * 6 + "b" * 5 + "1"  # 12 chars, has upper, lower, digit
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_with_only_punctuation_for_digit_requirement(self):
        # Arrange
        password = "Abcdefghijk!"  # 12 chars, has upper, lower, punctuation
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})