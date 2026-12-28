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
            (123456789012, ("error", {"password": ["must be a string"]})),
            (["StrongP@ssw0rd!"], ("error", {"password": ["must be a string"]})),
            ({"password": "StrongP@ssw0rd!"}, ("error", {"password": ["must be a string"]})),
        ]
    )
    def test_password_not_string(self, password, expected):
        result = validate_password(password)
        assert result == expected

    @pytest.mark.parametrize(
        "password,expected_errors",
        [
            ("", [
                "should be at least 12 character(s) and at most 72 character(s)",
                "at least one lower case character",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            ("short", [
                "should be at least 12 character(s) and at most 72 character(s)",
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
                "should be at least 12 character(s) and at most 72 character(s)"
            ]),
            ("aA1" * 25, []),  # 75 chars, too long
        ]
    )
    def test_password_various_failures(self, password, expected_errors):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        if len(password) > 72:
            assert result[0] == "error"
            assert "should be at least 12 character(s) and at most 72 character(s)" in result[1]["password"]
        elif expected_errors:
            assert result[0] == "error"
            for err in expected_errors:
                assert err in result[1]["password"]
        else:
            # This branch is only for the too-long password
            assert result[0] == "error"
            assert "should be at least 12 character(s) and at most 72 character(s)" in result[1]["password"]

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1b2c3d4e5f6",
            "ValidPassword123",
            "Another$trongPassw0rd",
            "Zyxwvutsrqp0N!",
            "aA1!aA1!aA1!",
            "A" * 12 + "b1!",
            "aB1!cD2@eF3#",
            "PasswordWith72Chars" + "A1!" * 16  # 72 chars
        ]
    )
    def test_password_success(self, password):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_too_long(self):
        # Arrange
        password = "A1b2c3d4e5f6" * 7  # 84 chars
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be at least 12 character(s) and at most 72 character(s)" in result[1]["password"]

    def test_multiple_errors(self):
        # Arrange
        password = "short"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s) and at most 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_all_errors(self):
        # Arrange
        password = ""
        # Act
        result = validate_password(password)
        # Assert
        errors = result[1]["password"]
        assert "should be at least 12 character(s) and at most 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    @pytest.mark.parametrize(
        "password,missing_error",
        [
            ("alllowercasepw", "at least one upper case character"),
            ("ALLUPPERCASEPW", "at least one lower case character"),
            ("NoDigitsOrPunct", "at least one digit or punctuation character"),
        ]
    )
    def test_specific_missing_character_type(self, password, missing_error):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert missing_error in result[1]["password"]

    def test_password_exactly_12_and_72_characters(self):
        # Arrange
        pw_12 = "A1b2c3d4e5f6"  # 12 chars, valid
        pw_72 = "A1b2c3d4e5f6" * 6  # 72 chars, valid
        # Act
        result_12 = validate_password(pw_12)
        result_72 = validate_password(pw_72)
        # Assert
        assert result_12 == ("ok", {"password": pw_12})
        assert result_72 == ("ok", {"password": pw_72})

    def test_password_just_below_and_above_length_limits(self):
        # Arrange
        pw_11 = "A1b2c3d4e5"  # 11 chars
        pw_73 = "A1b2c3d4e5f6" * 6 + "A"  # 73 chars
        # Act
        result_11 = validate_password(pw_11)
        result_73 = validate_password(pw_73)
        # Assert
        assert result_11[0] == "error"
        assert "should be at least 12 character(s) and at most 72 character(s)" in result_11[1]["password"]
        assert result_73[0] == "error"
        assert "should be at least 12 character(s) and at most 72 character(s)" in result_73[1]["password"]