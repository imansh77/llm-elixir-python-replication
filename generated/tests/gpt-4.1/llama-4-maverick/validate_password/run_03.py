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
            ("short", ("error", {
                "password": [
                    "should be between 12 and 72 character(s)",
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            })),
            ("alllowercasepassword", ("error", {
                "password": [
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            })),
            ("ALLUPPERCASEPASSWORD", ("error", {
                "password": [
                    "at least one lower case character",
                    "at least one digit or punctuation character"
                ]
            })),
            ("NoDigitsOrPunct", ("error", {
                "password": [
                    "at least one digit or punctuation character"
                ]
            })),
            ("nouppercase123!", ("error", {
                "password": [
                    "at least one upper case character"
                ]
            })),
            ("NOLOWERCASE123!", ("error", {
                "password": [
                    "at least one lower case character"
                ]
            })),
            ("Short1A!", ("error", {
                "password": [
                    "should be between 12 and 72 character(s)"
                ]
            })),
            ("StrongP@ssw0rd!", ("ok", {"password": "StrongP@ssw0rd!"})),
            ("A1b2C3d4E5f6", ("ok", {"password": "A1b2C3d4E5f6"})),
            ("aA1!aA1!aA1!", ("ok", {"password": "aA1!aA1!aA1!"})),
        ]
    )
    def test_various_password_cases(self, password, expected):
        # Act
        result = validate_password(password)
        # Assert
        assert result == expected

    def test_password_too_long(self):
        # Arrange
        password = "A1b" * 25  # 75 chars, all requirements met except length
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    def test_password_exactly_12_and_72_chars(self):
        # Arrange
        pw_12 = "A1b2C3d4E5f6"  # 12 chars, meets all requirements
        pw_72 = "A1b2C3d4E5f6" * 6  # 72 chars, meets all requirements
        # Act & Assert
        assert validate_password(pw_12) == ("ok", {"password": pw_12})
        assert validate_password(pw_72) == ("ok", {"password": pw_72})

    @pytest.mark.parametrize(
        "password,missing_message",
        [
            ("a" * 12, "at least one upper case character"),
            ("A" * 12, "at least one lower case character"),
            ("AaaaaaaaAaaa", "at least one digit or punctuation character"),
            ("A1aaaaaaaaaa", None),  # valid
            ("a1aaaaaaaaaa", "at least one upper case character"),
            ("A!aaaaaaaaaa", "at least one lower case character"),
        ]
    )
    def test_missing_character_types(self, password, missing_message):
        # Act
        result = validate_password(password)
        # Assert
        if missing_message is None:
            assert result[0] == "ok"
        else:
            assert result[0] == "error"
            assert missing_message in result[1]["password"]

    def test_multiple_errors_returned(self):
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

    def test_password_with_only_digits_and_punct(self):
        # Arrange
        password = "123456789012"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors

    def test_password_with_whitespace(self):
        # Arrange
        password = "A1b2C3d4E5f6 "  # 13 chars, includes whitespace
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_with_unicode_characters(self):
        # Arrange
        password = "A1b2C3d4E5f6é"  # 13 chars, includes unicode
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_all_requirements_but_too_short(self):
        # Arrange
        password = "A1b!"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]