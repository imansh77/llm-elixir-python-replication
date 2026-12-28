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
            ("", ["should be at least 12 character(s) and at most 72 character(s)",
                  "at least one lower case character",
                  "at least one upper case character",
                  "at least one digit or punctuation character"]),
            ("short", ["should be at least 12 character(s) and at most 72 character(s)",
                       "at least one upper case character",
                       "at least one digit or punctuation character"]),
            ("alllowercase", ["should be at least 12 character(s) and at most 72 character(s)",
                              "at least one upper case character",
                              "at least one digit or punctuation character"]),
            ("ALLUPPERCASE", ["should be at least 12 character(s) and at most 72 character(s)",
                              "at least one lower case character",
                              "at least one digit or punctuation character"]),
            ("NoDigitsOrPunct", ["at least one digit or punctuation character"]),
            ("nouppercase123!", ["at least one upper case character"]),
            ("NOLOWERCASE123!", ["at least one lower case character"]),
            ("NoDigitsOrPuncts", ["at least one digit or punctuation character"]),
            ("Short1A!", ["should be at least 12 character(s) and at most 72 character(s)"]),
        ]
    )
    def test_password_various_failures(self, password, expected_errors):
        result = validate_password(password)
        assert result[0] == "error"
        assert "password" in result[1]
        # All expected errors should be present
        for err in expected_errors:
            assert err in result[1]["password"]
        # No unexpected errors
        assert set(result[1]["password"]) == set(expected_errors)

    def test_password_too_long(self):
        password = "A" * 73 + "a1!"
        expected_errors = [
            "should be at least 12 character(s) and at most 72 character(s)",
            "at least one lower case character",
            "at least one digit or punctuation character"
        ]
        result = validate_password(password)
        assert result[0] == "error"
        for err in expected_errors:
            assert err in result[1]["password"]

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1b2c3d4e5f6",
            "Password123!",
            "ValidPassword_1",
            "A" * 11 + "a1!",  # 14 chars, meets all requirements
            "aB1!aB1!aB1!",
            "Zyxwvutsrqp1!",
            "Abcdefghijk1!",
            "A" * 36 + "a1b2c3d4e5f6g7h8i9j0!",  # 60+ chars, valid
            "A" * 71 + "a",  # 72 chars, valid if contains lower and digit/punct
        ]
    )
    def test_password_valid(self, password):
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_multiple_errors(self):
        password = "short"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s) and at most 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_all_requirements_missing(self):
        password = ""
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be at least 12 character(s) and at most 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_edge_case_exactly_12_and_72_chars(self):
        # 12 chars, meets all requirements
        password_12 = "Abcdefghij1!"
        result_12 = validate_password(password_12)
        assert result_12 == ("ok", {"password": password_12})

        # 72 chars, meets all requirements
        password_72 = "A" * 35 + "a" * 35 + "1!"
        assert len(password_72) == 72
        result_72 = validate_password(password_72)
        assert result_72 == ("ok", {"password": password_72})

    def test_edge_case_just_below_and_above_length(self):
        # 11 chars, should fail
        password_11 = "Abcdefg1!"
        result_11 = validate_password(password_11)
        assert result_11[0] == "error"
        assert "should be at least 12 character(s) and at most 72 character(s)" in result_11[1]["password"]

        # 73 chars, should fail
        password_73 = "A" * 72 + "a"
        result_73 = validate_password(password_73)
        assert result_73[0] == "error"
        assert "should be at least 12 character(s) and at most 72 character(s)" in result_73[1]["password"]