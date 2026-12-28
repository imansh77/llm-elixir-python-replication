import pytest
from implementation import validate_password

class TestValidatePassword:
    @pytest.mark.parametrize("password, expected", [
        (None, ("error", {"password": ["can't be blank"]})),
        ("", ("error", {"password": ["should be between 12 and 72 character(s)"]})),
        ("short", ("error", {"password": ["should be between 12 and 72 character(s)"]})),
        ("a" * 73, ("error", {"password": ["should be between 12 and 72 character(s)"]})),
        ("alllowercase", ("error", {"password": ["at least one upper case character", "at least one digit or punctuation character"]})),
        ("ALLUPPERCASE", ("error", {"password": ["at least one lower case character", "at least one digit or punctuation character"]})),
        ("1234567890!", ("error", {"password": ["at least one lower case character", "at least one upper case character"]})),
        ("ValidPass123!", ("ok", {"password": "ValidPass123!"})),
    ])
    def test_validate_password(self, password, expected):
        assert validate_password(password) == expected

    def test_multiple_errors(self):
        password = "weak"
        expected = ("error", {
            "password": [
                "should be between 12 and 72 character(s)",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]
        })
        assert validate_password(password) == expected

    def test_valid_password(self):
        password = "StrongP@ssw0rd!"
        expected = ("ok", {"password": "StrongP@ssw0rd!"})
        assert validate_password(password) == expected

    def test_non_string_input(self):
        password = 12345
        expected = ("error", {"password": ["must be a string"]})
        assert validate_password(password) == expected