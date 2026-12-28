import pytest
from implementation import validate_password

class TestValidatePassword:
    @pytest.mark.parametrize("password, expected", [
        (None, ("error", {"password": ["can't be blank"]})),
        ("", ("error", {"password": ["should be at least 12 character(s)"]})),
        ("short", ("error", {"password": ["should be at least 12 character(s)"]})),
        ("a" * 73, ("error", {"password": ["should be at most 72 character(s)"]})),
        ("weakpassword", ("error", {"password": ["at least one upper case character", "at least one digit or punctuation character"]})),
        ("WEAKPASSWORD", ("error", {"password": ["at least one lower case character", "at least one digit or punctuation character"]})),
        ("weakPASSWORD", ("error", {"password": ["at least one digit or punctuation character"]})),
        ("StrongP@ssw0rd!", ("ok", {"password": "StrongP@ssw0rd!"})),
        ("ValidPass123!", ("ok", {"password": "ValidPass123!"})),
    ])
    def test_validate_password(self, password, expected):
        assert validate_password(password) == expected

    def test_validate_password_with_non_string_input(self):
        assert validate_password(123) == ("error", {"password": ["must be a string"]})

    def test_validate_password_with_multiple_errors(self):
        password = "weak"
        expected = ("error", {
            "password": [
                "should be at least 12 character(s)",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]
        })
        assert validate_password(password) == expected