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
            ("alllowercase", ["should be between 12 and 72 character(s)",
                              "at least one upper case character",
                              "at least one digit or punctuation character"]),
            ("ALLUPPERCASE", ["should be between 12 and 72 character(s)",
                              "at least one lower case character",
                              "at least one digit or punctuation character"]),
            ("12345678901", ["should be between 12 and 72 character(s)",
                             "at least one lower case character",
                             "at least one upper case character"]),
            ("lowercaseonlypassword", [
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            ("UPPERCASEONLYPASSWORD", [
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
            ("NoDigitsOrPuncts", [
                "at least one digit or punctuation character"
            ]),
            ("Short1A!", [
                "should be between 12 and 72 character(s)"
            ]),
            ("a" * 73, [
                "should be between 12 and 72 character(s)",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
        ]
    )
    def test_password_invalid_cases(self, password, expected_errors):
        result = validate_password(password)
        assert result[0] == "error"
        assert "password" in result[1]
        # All expected errors should be present
        for err in expected_errors:
            assert err in result[1]["password"]
        # No unexpected errors
        assert set(result[1]["password"]) == set(expected_errors)

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1b2c3d4e5f6",
            "ValidPassword123",
            "ThisIsAValidPassword_2024",
            "UPPERlower123!",
            "aB1!aB1!aB1!",
            "Zyxwvutsrqpo9876!",
            "A" * 11 + "b1!",  # 14 chars, meets all requirements
            "aB3" + "x" * 69,  # 72 chars, meets all requirements
        ]
    )
    def test_password_valid(self, password):
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_multiple_errors_accumulate(self):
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

    def test_all_errors_for_empty_string(self):
        password = ""
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_password_exactly_12_and_72_characters(self):
        # 12 chars, meets all requirements
        password_12 = "Abcdefghij1!"
        result_12 = validate_password(password_12)
        assert result_12 == ("ok", {"password": password_12})

        # 72 chars, meets all requirements
        password_72 = "A1b" + "x" * 69  # 3 + 69 = 72
        result_72 = validate_password(password_72)
        assert result_72 == ("ok", {"password": password_72})

    def test_password_too_long(self):
        password = "A1b" + "x" * 70  # 73 chars
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    def test_password_with_only_punctuation_and_digits(self):
        password = "1234567890!@#$"
        # Lacks upper and lower case
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors

    def test_password_with_unicode_characters(self):
        # Unicode letters should not count as [a-z] or [A-Z]
        password = "密码Password123!"
        # Should pass because 'P' is uppercase, 'a' is lowercase, '1' is digit
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_whitespace(self):
        password = "Abcdefghij1! "
        # Whitespace is allowed, as long as other requirements are met
        result = validate_password(password)
        assert result == ("ok", {"password": password})