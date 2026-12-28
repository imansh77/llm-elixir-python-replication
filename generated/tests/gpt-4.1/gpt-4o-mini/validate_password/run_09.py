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
        # Act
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
        # Ensure no unexpected errors
        assert sorted(result[1]["password"]) == sorted(expected_errors)

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1bcdefghijkl",
            "ValidPassword123",
            "ThisIsAValidPasswordWith1!",
            "A" * 11 + "a1!",  # 14 chars, meets all requirements
            "a" * 11 + "A1!",  # 14 chars, meets all requirements
            "aA1!" + "b" * 8,  # 12 chars, meets all requirements
            "A" * 36 + "a" * 36 + "1",  # 73 chars would fail, 72 chars is ok
        ]
    )
    def test_password_valid_cases(self, password):
        # Arrange
        if len(password) > 72:
            pytest.skip("Password exceeds max length, not a valid case")
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_exact_min_length(self):
        password = "A1bcdefghijk"  # 12 chars, meets all requirements
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_exact_max_length(self):
        password = "A" * 36 + "a" * 35 + "1"  # 72 chars, meets all requirements
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_multiple_errors_returned(self):
        password = "short"
        result = validate_password(password)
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

    @pytest.mark.parametrize(
        "password,missing_type_error",
        [
            ("A" * 12, "at least one lower case character"),
            ("a" * 12, "at least one upper case character"),
            ("A" * 6 + "a" * 6, "at least one digit or punctuation character"),
        ]
    )
    def test_missing_character_types(self, password, missing_type_error):
        result = validate_password(password)
        assert result[0] == "error"
        assert missing_type_error in result[1]["password"]

    def test_password_with_only_digits_and_symbols(self):
        password = "1234567890!@#"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors

    def test_password_with_whitespace(self):
        password = "A1bcdefghij k"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_unicode_characters(self):
        password = "A1bcdefghijñ"
        result = validate_password(password)
        # Unicode lower-case letter should count as lower-case
        assert result == ("ok", {"password": password})

    def test_password_too_long(self):
        password = "A1bcdefghij" + "a" * 62  # 74 chars
        assert len(password) > 72
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]