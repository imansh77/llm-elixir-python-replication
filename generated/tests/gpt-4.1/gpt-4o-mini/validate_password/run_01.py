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
            ("", ["should be between 12 and 72 character(s)",
                  "at least one lower case character",
                  "at least one upper case character",
                  "at least one digit or punctuation character"]),
            ("short", ["should be between 12 and 72 character(s)",
                       "at least one upper case character",
                       "at least one digit or punctuation character"]),
            ("alllowercasepw", ["at least one upper case character",
                                "at least one digit or punctuation character"]),
            ("ALLUPPERCASEPW", ["at least one lower case character",
                                "at least one digit or punctuation character"]),
            ("NoDigitsOrPunct", ["at least one digit or punctuation character"]),
            ("nouppercase123!", ["at least one upper case character"]),
            ("NOLOWERCASE123!", ["at least one lower case character"]),
            ("Short1A!", ["should be between 12 and 72 character(s)"]),
            ("a" * 73 + "A1!", ["should be between 12 and 72 character(s)"]),
        ]
    )
    def test_password_invalid_cases(self, password, expected_errors):
        result = validate_password(password)
        assert result[0] == "error"
        assert "password" in result[1]
        for error in expected_errors:
            assert error in result[1]["password"]
        # No unexpected errors
        assert set(result[1]["password"]) == set(expected_errors)

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1bcdefghijkl",
            "ValidPassword123",
            "ThisIsAValidPasswordWith123!",
            "A" * 11 + "a1!",
            "aA1!" + "b" * 8,
            "A1!bcdefghijklmnopqrstuvwxyz",
            "Abcdefghij1!",
            "A1!bcdefghijklmnopqrstuvwxyz" * 2,  # 48 chars
            "A1!bcdefghijklmnopqrstuvwxyz" * 2 + "A1!bcdefghijklmnop",  # 72 chars
        ]
    )
    def test_password_valid(self, password):
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_multiple_errors(self):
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

    def test_all_errors(self):
        password = ""
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 4

    @pytest.mark.parametrize(
        "password",
        [
            "A1!bcdefghijklmnopqrstuvwxyz" * 3,  # 72 chars exactly
        ]
    )
    def test_password_max_length(self, password):
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    @pytest.mark.parametrize(
        "password",
        [
            "A1!bcdefghijklmnopqrstuvwxyz" * 3 + "A",  # 73 chars
        ]
    )
    def test_password_above_max_length(self, password):
        assert len(password) == 73
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]