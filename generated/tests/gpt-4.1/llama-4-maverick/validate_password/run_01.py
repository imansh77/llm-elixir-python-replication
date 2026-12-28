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
            ("Abcdefghij1!", (
                "ok",
                {"password": "Abcdefghij1!"}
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
            # All requirements met, with digit only
            ("PasswordWith1s", (
                "ok",
                {"password": "PasswordWith1s"}
            )),
            # All requirements met, with punctuation only
            ("PasswordWith!@", (
                "ok",
                {"password": "PasswordWith!@"}
            )),
        ]
    )
    def test_validate_password_various_cases(self, password, expected):
        # Act
        result = validate_password(password)
        # Assert
        assert result == expected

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

    def test_blank_string_returns_all_errors(self):
        # Arrange
        password = ""
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    @pytest.mark.parametrize(
        "password",
        [
            "A" * 11 + "b1",  # 13 chars, but only one lowercase, one digit, no uppercase
            "abcdefghijklm",   # 13 chars, only lowercase
            "ABCDEFGHIJKLM",   # 13 chars, only uppercase
            "1234567890123",   # 13 chars, only digits
        ]
    )
    def test_passwords_missing_multiple_requirements(self, password):
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "password" in result[1]
        assert len(result[1]["password"]) >= 1

    def test_password_exactly_minimum_length(self):
        # Arrange
        password = "A1bcdefghijk"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "ok"
        assert result[1]["password"] == password

    def test_password_exactly_maximum_length(self):
        # Arrange
        password = "A" + "b" * 70 + "1"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "ok"
        assert result[1]["password"] == password

    def test_password_above_maximum_length(self):
        # Arrange
        password = "A" + "b" * 71 + "1"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    def test_password_below_minimum_length(self):
        # Arrange
        password = "Abc1"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]