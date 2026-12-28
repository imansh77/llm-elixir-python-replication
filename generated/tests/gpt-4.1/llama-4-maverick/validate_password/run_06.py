# test_validate_password.py

import pytest
from implementation import validate_password

class TestValidatePassword:
    @pytest.mark.parametrize(
        "password,expected",
        [
            # None password
            (None, ("error", {"password": ["can't be blank"]})),
            # Empty string (should trigger length and all complexity errors)
            ("", (
                "error",
                {
                    "password": [
                        "should be between 12 and 72 character(s)",
                        "at least one lower case character",
                        "at least one upper case character",
                        "at least one digit or punctuation character"
                    ]
                }
            )),
            # Too short, missing all complexity
            ("short", (
                "error",
                {
                    "password": [
                        "should be between 12 and 72 character(s)",
                        "at least one upper case character",
                        "at least one digit or punctuation character"
                    ]
                }
            )),
            # Too long
            ("A" * 73, (
                "error",
                {
                    "password": [
                        "should be between 12 and 72 character(s)",
                        "at least one lower case character",
                        "at least one digit or punctuation character"
                    ]
                }
            )),
            # No lowercase
            ("PASSWORD123!", (
                "error",
                {
                    "password": [
                        "at least one lower case character"
                    ]
                }
            )),
            # No uppercase
            ("password123!", (
                "error",
                {
                    "password": [
                        "at least one upper case character"
                    ]
                }
            )),
            # No digit or punctuation
            ("PasswordOnly", (
                "error",
                {
                    "password": [
                        "at least one digit or punctuation character"
                    ]
                }
            )),
            # Missing uppercase and digit/punctuation
            ("weakpassword", (
                "error",
                {
                    "password": [
                        "at least one upper case character",
                        "at least one digit or punctuation character"
                    ]
                }
            )),
            # Missing lowercase and digit/punctuation
            ("WEAKPASSWORD", (
                "error",
                {
                    "password": [
                        "at least one lower case character",
                        "at least one digit or punctuation character"
                    ]
                }
            )),
            # Missing lowercase and uppercase
            ("123456789012", (
                "error",
                {
                    "password": [
                        "at least one lower case character",
                        "at least one upper case character"
                    ]
                }
            )),
            # All requirements met, minimum length
            ("Abcdefg12345", (
                "ok",
                {"password": "Abcdefg12345"}
            )),
            # All requirements met, maximum length
            ("A" + "b" * 70 + "1", (
                "ok",
                {"password": "A" + "b" * 70 + "1"}
            )),
            # All requirements met, with punctuation
            ("StrongP@ssw0rd!", (
                "ok",
                {"password": "StrongP@ssw0rd!"}
            )),
            # All requirements met, with underscore
            ("ValidPass_word1", (
                "ok",
                {"password": "ValidPass_word1"}
            )),
            # All requirements met, with special char at start
            ("!Password1234", (
                "ok",
                {"password": "!Password1234"}
            )),
        ]
    )
    def test_validate_password_various_cases(self, password, expected):
        # Act
        result = validate_password(password)
        # Assert
        assert result == expected

    def test_multiple_errors_returned_together(self):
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

    @pytest.mark.parametrize(
        "password,missing_error",
        [
            ("Abcdefghijkl", "at least one digit or punctuation character"),
            ("abcdefghijk1", "at least one upper case character"),
            ("ABCDEFGHIJK1", "at least one lower case character"),
        ]
    )
    def test_single_missing_requirement(self, password, missing_error):
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert missing_error in result[1]["password"]

    def test_password_exactly_12_characters(self):
        # Arrange
        password = "Abcdefg12345"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_exactly_72_characters(self):
        # Arrange
        password = "A" + "b" * 70 + "1"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_over_72_characters(self):
        # Arrange
        password = "A" + "b" * 71 + "1"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    def test_password_with_all_special_characters(self):
        # Arrange
        password = "Aa!@#$%^&*_12"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_with_unicode_characters(self):
        # Arrange
        password = "Abcdefg12345😊"
        # Act
        result = validate_password(password)
        # Assert
        # Unicode emoji does not count as digit or punctuation, but all requirements are met
        assert result == ("ok", {"password": password})

    def test_password_with_only_spaces(self):
        # Arrange
        password = " " * 12
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors