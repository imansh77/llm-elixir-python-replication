# test_validate_password.py

import pytest
from implementation import validate_password

class TestValidatePassword:
    @pytest.mark.parametrize(
        "password,expected",
        [
            (None, ("error", {"password": ["can't be blank"]})),
            ("", ("error", {
                "password": [
                    "should be at least 12 character(s)",
                    "at least one lower case character",
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            })),
            (123456789012, ("error", {"password": ["must be a string"]})),
        ]
    )
    def test_blank_and_invalid_type(self, password, expected):
        # Arrange/Act
        result = validate_password(password)
        # Assert
        assert result == expected

    @pytest.mark.parametrize(
        "password,expected_errors",
        [
            # Too short, missing all complexity
            ("short", [
                "should be at least 12 character(s)",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            # Too short, has upper and digit
            ("Short1", [
                "should be at least 12 character(s)"
            ]),
            # Too long
            ("A" * 73, [
                "should be at most 72 character(s)",
                "at least one lower case character",
                "at least one digit or punctuation character"
            ]),
            # No lowercase
            ("PASSWORD123!", [
                "at least one lower case character"
            ]),
            # No uppercase
            ("password123!", [
                "at least one upper case character"
            ]),
            # No digit or punctuation
            ("PasswordOnly", [
                "at least one digit or punctuation character"
            ]),
            # No uppercase and no digit/punctuation
            ("weakpassword", [
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            # No lowercase and no digit/punctuation
            ("WEAKPASSWORD", [
                "at least one lower case character",
                "at least one digit or punctuation character"
            ]),
            # No lowercase and no uppercase
            ("123456789012", [
                "at least one lower case character",
                "at least one upper case character"
            ]),
        ]
    )
    def test_invalid_passwords(self, password, expected_errors):
        # Arrange/Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "password" in result[1]
        assert sorted(result[1]["password"]) == sorted(expected_errors)

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1b2c3d4e5F6",
            "ValidPassword123",
            "UPPERlower123!",
            "aB1!aB1!aB1!",
            "ZyxwvutsrQ1!",
            "Abcdefghijk1!",
            "A" * 11 + "b1!",  # 14 chars, meets all requirements
            "A" * 60 + "b1!",  # 63 chars, meets all requirements
            "A" * 70 + "b1!",  # 72 chars, meets all requirements
        ]
    )
    def test_valid_passwords(self, password):
        # Arrange/Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_multiple_errors(self):
        # Arrange
        password = "short"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "password" in result[1]
        assert "should be at least 12 character(s)" in result[1]["password"]
        assert "at least one upper case character" in result[1]["password"]
        assert "at least one digit or punctuation character" in result[1]["password"]

    def test_edge_case_exactly_12_and_72_chars(self):
        # Arrange
        pw_12 = "A1b2c3d4e5F6"  # 12 chars, meets all requirements
        pw_72 = "A" * 60 + "b1CdefgH!"  # 72 chars, meets all requirements
        # Act
        result_12 = validate_password(pw_12)
        result_72 = validate_password(pw_72)
        # Assert
        assert result_12 == ("ok", {"password": pw_12})
        assert result_72 == ("ok", {"password": pw_72})

    @pytest.mark.parametrize(
        "password",
        [
            "A" * 11 + "b1",  # 13 chars, missing uppercase
            "A" * 12,         # 12 chars, missing lower, digit/punct
            "a" * 12,         # 12 chars, missing upper, digit/punct
            "A" * 12,         # 12 chars, missing lower, digit/punct
            "Abcdefghijkl",    # 12 chars, missing digit/punct
            "ABCDEFGHIJKL",    # 12 chars, missing lower, digit/punct
            "abcdefghijk1",    # 12 chars, missing upper
        ]
    )
    def test_various_missing_requirements(self, password):
        # Arrange/Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "password" in result[1]
        assert isinstance(result[1]["password"], list)
        assert len(result[1]["password"]) >= 1