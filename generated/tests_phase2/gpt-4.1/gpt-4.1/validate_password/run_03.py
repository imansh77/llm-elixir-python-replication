# test_validate_password.py

import pytest
from implementation import validate_password

@pytest.fixture
def valid_password():
    # Meets all requirements: length, upper, lower, digit, punctuation
    return "ValidP@ssw0rd12"

class TestValidatePassword:
    def test_valid_password_returns_ok(self, valid_password):
        # Arrange & Act
        result = validate_password(valid_password)
        # Assert
        assert result == ("ok", {"password": valid_password})

    @pytest.mark.parametrize(
        "input_pw",
        [None, ""]
    )
    def test_blank_password_returns_cant_be_blank(self, input_pw):
        # Arrange & Act
        result = validate_password(input_pw)
        # Assert
        assert result == ("error", {"password": ["can't be blank"]})

    def test_non_string_password_returns_cant_be_blank(self):
        # Arrange & Act
        result = validate_password(123456789012)
        # Assert
        assert result == ("error", {"password": ["can't be blank"]})

    @pytest.mark.parametrize(
        "pw,expected",
        [
            ("Short1A!", ["should be at least 12 character(s)"]),
            ("", ["can't be blank"]),
            ("a" * 73 + "A1!", ["should be at most 72 character(s)"]),
        ]
    )
    def test_length_constraints(self, pw, expected):
        # Arrange & Act
        result = validate_password(pw)
        # Assert
        if pw == "":
            assert result == ("error", {"password": ["can't be blank"]})
        elif len(pw) < 12:
            assert "should be at least 12 character(s)" in result[1]["password"]
        elif len(pw) > 72:
            assert "should be at most 72 character(s)" in result[1]["password"]

    @pytest.mark.parametrize(
        "pw,missing_msg",
        [
            ("A" * 12 + "1!", "at least one lower case character"),
            ("a" * 12 + "1!", "at least one upper case character"),
            ("aA" * 6, "at least one digit or punctuation character"),
        ]
    )
    def test_missing_character_types(self, pw, missing_msg):
        # Arrange & Act
        result = validate_password(pw)
        # Assert
        assert result[0] == "error"
        assert missing_msg in result[1]["password"]

    def test_multiple_errors_returned(self):
        # Arrange
        pw = "short"
        # Act
        result = validate_password(pw)
        # Assert
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_missing_upper_and_digit(self):
        # Arrange
        pw = "weakpassword"
        # Act
        result = validate_password(pw)
        # Assert
        assert result == (
            "error",
            {
                "password": [
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            }
        )

    def test_missing_lower_and_digit(self):
        # Arrange
        pw = "PASSWORDPASSWORD"
        # Act
        result = validate_password(pw)
        # Assert
        assert result == (
            "error",
            {
                "password": [
                    "at least one lower case character",
                    "at least one digit or punctuation character"
                ]
            }
        )

    def test_missing_lower_and_upper(self):
        # Arrange
        pw = "123456789012!"
        # Act
        result = validate_password(pw)
        # Assert
        assert result == (
            "error",
            {
                "password": [
                    "at least one lower case character",
                    "at least one upper case character"
                ]
            }
        )

    def test_password_exactly_12_and_72_characters(self):
        # Arrange
        pw_12 = "A1a" + "b" * 9  # 12 chars, meets all requirements
        pw_72 = "A1a" + "b" * 69  # 72 chars, meets all requirements
        # Act
        result_12 = validate_password(pw_12)
        result_72 = validate_password(pw_72)
        # Assert
        assert result_12 == ("ok", {"password": pw_12})
        assert result_72 == ("ok", {"password": pw_72})

    @pytest.mark.parametrize(
        "pw",
        [
            "A1a" + "b" * 69,  # 72 chars, valid
            "A1a" + "b" * 68,  # 71 chars, valid
            "A1a" + "b" * 70,  # 73 chars, invalid
        ]
    )
    def test_upper_length_boundaries(self, pw):
        # Arrange & Act
        result = validate_password(pw)
        # Assert
        if len(pw) <= 72:
            assert result == ("ok", {"password": pw})
        else:
            assert result[0] == "error"
            assert "should be at most 72 character(s)" in result[1]["password"]

    @pytest.mark.parametrize(
        "pw",
        [
            "A1a" + "b" * 8,  # 11 chars, invalid
            "A1a" + "b" * 9,  # 12 chars, valid
        ]
    )
    def test_lower_length_boundaries(self, pw):
        # Arrange & Act
        result = validate_password(pw)
        # Assert
        if len(pw) < 12:
            assert result[0] == "error"
            assert "should be at least 12 character(s)" in result[1]["password"]
        else:
            assert result == ("ok", {"password": pw})

    def test_password_with_only_special_characters(self):
        # Arrange
        pw = "!@#$%^&*_!@#$%^&*_"  # 18 chars, no upper/lower/digit
        # Act
        result = validate_password(pw)
        # Assert
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]
        assert "at least one upper case character" in result[1]["password"]

    def test_password_with_unicode_characters(self):
        # Arrange
        pw = "Äbcdefghijk1!"  # Contains uppercase unicode, lower, digit, punctuation
        # Act
        result = validate_password(pw)
        # Assert
        assert result == ("ok", {"password": pw})