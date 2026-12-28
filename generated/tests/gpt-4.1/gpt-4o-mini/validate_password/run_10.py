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
            ("", ["should be between 12 and 72 character(s)", "at least one lower case character", "at least one upper case character", "at least one digit or punctuation character"]),
            ("short", ["should be between 12 and 72 character(s)", "at least one upper case character", "at least one digit or punctuation character"]),
            ("alllowercasepw", ["at least one upper case character", "at least one digit or punctuation character"]),
            ("ALLUPPERCASEPW", ["at least one lower case character", "at least one digit or punctuation character"]),
            ("NoDigitsOrPunct", ["at least one digit or punctuation character"]),
            ("nouppercase123!", ["at least one upper case character"]),
            ("NOLOWERCASE123!", ["at least one lower case character"]),
            ("Short1A!", ["should be between 12 and 72 character(s)"]),
            ("a" * 73 + "A1!", ["should be between 12 and 72 character(s)"]),
        ]
    )
    def test_password_various_failures(self, password, expected_errors):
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
            "A1b2c3d4e5f6",
            "ValidPassword123",
            "ThisIsAValidPasswordWith123!",
            "A" * 12 + "b1!",
            "aB1!" + "x" * 8,
            "Zyxwvutsrqp1!",
            "PasswordWith72Chars" + "A" * (72 - len("PasswordWith72Chars")),
        ]
    )
    def test_password_valid(self, password):
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_exactly_12_and_72_characters(self):
        pw_12 = "Abcdefghij1!"
        pw_72 = "A" + "b" * 69 + "1!"
        assert len(pw_12) == 12
        assert len(pw_72) == 72
        assert validate_password(pw_12) == ("ok", {"password": pw_12})
        assert validate_password(pw_72) == ("ok", {"password": pw_72})

    @pytest.mark.parametrize(
        "password,expected_errors",
        [
            ("", ["should be between 12 and 72 character(s)", "at least one lower case character", "at least one upper case character", "at least one digit or punctuation character"]),
            ("short", ["should be between 12 and 72 character(s)", "at least one upper case character", "at least one digit or punctuation character"]),
            ("alllowercasepw", ["at least one upper case character", "at least one digit or punctuation character"]),
            ("ALLUPPERCASEPW", ["at least one lower case character", "at least one digit or punctuation character"]),
            ("NoDigitsOrPunct", ["at least one digit or punctuation character"]),
            ("nouppercase123!", ["at least one upper case character"]),
            ("NOLOWERCASE123!", ["at least one lower case character"]),
            ("Short1A!", ["should be between 12 and 72 character(s)"]),
            ("a" * 73 + "A1!", ["should be between 12 and 72 character(s)"]),
        ]
    )
    def test_multiple_errors_returned(self, password, expected_errors):
        result = validate_password(password)
        assert result[0] == "error"
        assert "password" in result[1]
        for error in expected_errors:
            assert error in result[1]["password"]
        assert set(result[1]["password"]) == set(expected_errors)

    def test_password_with_only_required_types(self):
        # Only one of each required type, minimum length
        password = "A1bcdefghijk"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_punctuation_instead_of_digit(self):
        password = "Abcdefghijk!"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_digit_instead_of_punctuation(self):
        password = "Abcdefghijk1"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_multiple_failures(self):
        password = "short"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_password_with_all_errors(self):
        password = ""
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 4