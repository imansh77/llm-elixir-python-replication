# test_validate_password.py

import pytest
from implementation import validate_password

class TestValidatePassword:
    @pytest.mark.parametrize(
        "input_value,expected",
        [
            (None, ("error", {"password": ["can't be blank"]})),
            ("", ("error", {"password": ["can't be blank"]})),
            ([], ("error", {"password": ["can't be blank"]})),
            ({}, ("error", {"password": ["can't be blank"]})),
            (123456789012, ("error", {"password": ["can't be blank"]})),
        ]
    )
    def test_blank_or_none_password(self, input_value, expected):
        # Act
        result = validate_password(input_value)
        # Assert
        assert result == expected

    @pytest.mark.parametrize(
        "password,expected_errors",
        [
            # Too short, missing all complexity
            ("", ["can't be blank"]),
            ("short", [
                "should be at least 12 character(s)",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            # Too short, but has complexity
            ("Short1!a", [
                "should be at least 12 character(s)"
            ]),
            # Too long
            ("A" * 73, [
                "should be at least 12 character(s)",
                "at least one lower case character",
                "at least one digit or punctuation character"
            ]),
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
            # No lowercase, no digit/punctuation
            ("PASSWORDONLY", [
                "at least one lower case character",
                "at least one digit or punctuation character"
            ]),
            # No uppercase, no digit/punctuation
            ("passwordonly", [
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            # No lowercase, no uppercase
            ("123456789012", [
                "at least one lower case character",
                "at least one upper case character"
            ]),
        ]
    )
    def test_complexity_constraints(self, password, expected_errors):
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert set(result[1]["password"]) == set(expected_errors)

    def test_multiple_failures(self):
        # Arrange
        password = "short"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1b2c3d4e5F6",
            "ValidPassword123",
            "UPPERlower123!",
            "aB1!aB1!aB1!",
            "ZyxwvutsrQ1!",
            "LongEnoughPasswordWith1!",
            "A" * 11 + "bC1!",
            "aB3!aB3!aB3!aB3!aB3!aB3!aB3!aB3!aB3!aB3!aB3!aB3!",  # 72 chars
        ]
    )
    def test_valid_passwords(self, password):
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    @pytest.mark.parametrize(
        "password,expected_errors",
        [
            # 72 chars, missing digit/punctuation
            ("A" * 36 + "b" * 36, [
                "at least one digit or punctuation character"
            ]),
            # 72 chars, missing uppercase
            ("a" * 36 + "1" * 36, [
                "at least one upper case character"
            ]),
            # 72 chars, missing lowercase
            ("A" * 36 + "1" * 36, [
                "at least one lower case character"
            ]),
        ]
    )
    def test_edge_case_72_char_passwords(self, password, expected_errors):
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert set(result[1]["password"]) == set(expected_errors)

    def test_error_messages_are_all_returned(self):
        # Arrange
        password = "short"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_password_not_modified(self):
        # Arrange
        password = "StrongP@ssw0rd!"
        # Act
        result = validate_password(password)
        # Assert
        assert result[1]["password"] == password