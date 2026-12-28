# test_validate_password.py

import pytest
from implementation import validate_password

class TestValidatePassword:
    @pytest.mark.parametrize(
        "password,expected",
        [
            (None, ("error", {"password": ["can't be blank"]})),
            ("", (
                "error",
                {
                    "password": [
                        "should be at least 12 character(s) and at most 72 character(s)",
                        "at least one lower case character",
                        "at least one upper case character",
                        "at least one digit or punctuation character"
                    ]
                }
            )),
        ]
    )
    def test_blank_and_none_password(self, password, expected):
        # Act
        result = validate_password(password)
        # Assert
        assert result == expected

    @pytest.mark.parametrize(
        "password,expected_errors",
        [
            # Too short, missing all requirements
            (
                "Short1!",
                [
                    "should be at least 12 character(s) and at most 72 character(s)",
                    "at least one lower case character",
                    "at least one upper case character"
                ]
            ),
            # Too short, but has all character types
            (
                "Ab1!",
                [
                    "should be at least 12 character(s) and at most 72 character(s)"
                ]
            ),
            # Too long
            (
                "A" * 73,
                [
                    "should be at least 12 character(s) and at most 72 character(s)",
                    "at least one lower case character",
                    "at least one digit or punctuation character"
                ]
            ),
        ]
    )
    def test_length_constraints(self, password, expected_errors):
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert set(result[1]["password"]) == set(expected_errors)

    @pytest.mark.parametrize(
        "password,expected_errors",
        [
            # No lowercase
            (
                "PASSWORD123!",
                ["at least one lower case character"]
            ),
            # No uppercase
            (
                "password123!",
                ["at least one upper case character"]
            ),
            # No digit or punctuation
            (
                "PasswordOnly",
                ["at least one digit or punctuation character"]
            ),
            # No lowercase, no digit/punctuation
            (
                "PASSWORDONLY",
                [
                    "at least one lower case character",
                    "at least one digit or punctuation character"
                ]
            ),
            # No uppercase, no digit/punctuation
            (
                "passwordonly",
                [
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            ),
            # No lowercase, no uppercase
            (
                "123456789012",
                [
                    "at least one lower case character",
                    "at least one upper case character"
                ]
            ),
            # No lowercase, no uppercase, no digit/punctuation (should fail all)
            (
                "            ",
                [
                    "at least one lower case character",
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            ),
        ]
    )
    def test_character_type_constraints(self, password, expected_errors):
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert set(result[1]["password"]) == set(expected_errors)

    def test_multiple_errors_accumulate(self):
        # Arrange
        password = "short"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s) and at most 72 character(s)" in errors
        assert "at least one lower case character" not in errors  # 'short' has lowercase
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1b2c3d4e5F6",
            "ValidPassword123!",
            "Zyxwvutsrqp0!",
            "A" * 11 + "bC1!",
            "Abcdefghijk1!",
            "A" * 36 + "b1C" + "!" * 32,  # 72 chars, all requirements
        ]
    )
    def test_valid_passwords(self, password):
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    @pytest.mark.parametrize(
        "password",
        [
            "A" * 73 + "b1!",  # 76 chars, too long
            "Abcdefghijklmno" * 6,  # 90 chars, too long
        ]
    )
    def test_too_long_passwords(self, password):
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be at least 12 character(s) and at most 72 character(s)" in result[1]["password"]

    def test_edge_case_exactly_12_and_72_characters(self):
        # Arrange
        pw_12 = "A1b2c3d4e5F6"  # 12 chars, all requirements
        pw_72 = "A1b2c3d4e5F6" * 6  # 72 chars, all requirements
        # Act & Assert
        assert validate_password(pw_12) == ("ok", {"password": pw_12})
        assert validate_password(pw_72) == ("ok", {"password": pw_72})

    def test_password_is_not_modified(self):
        # Arrange
        password = "StrongP@ssw0rd!"
        # Act
        result = validate_password(password)
        # Assert
        assert result[1]["password"] is password

    def test_error_map_structure(self):
        # Arrange
        password = None
        # Act
        result = validate_password(password)
        # Assert
        assert isinstance(result, tuple)
        assert result[0] == "error"
        assert isinstance(result[1], dict)
        assert "password" in result[1]
        assert isinstance(result[1]["password"], list)
        assert all(isinstance(msg, str) for msg in result[1]["password"])