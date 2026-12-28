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
            # Too short, has upper, lower, digit
            ("Short1", [
                "should be at least 12 character(s)"
            ]),
            # Too long
            ("A" * 73, [
                "should be at most 72 character(s)",
                "at least one lower case character",
                "at least one digit or punctuation character"
            ]),
            # No uppercase, no digit/punct
            ("weakpassword", [
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            # No lowercase, no digit/punct
            ("WEAKPASSWORD", [
                "at least one lower case character",
                "at least one digit or punctuation character"
            ]),
            # No digit/punct
            ("Weakpasswords", [
                "at least one digit or punctuation character"
            ]),
            # No lowercase
            ("WEAKPASSWORD1", [
                "at least one lower case character"
            ]),
            # No uppercase
            ("weakpassword1", [
                "at least one upper case character"
            ]),
            # No digit, but has punctuation
            ("Weakpassword!", []),
            # No punctuation, but has digit
            ("Weakpassword1", []),
            # Only digit/punct missing
            ("Weakpasswords", [
                "at least one digit or punctuation character"
            ]),
            # Only upper missing
            ("weakpassword1!", [
                "at least one upper case character"
            ]),
            # Only lower missing
            ("WEAKPASSWORD1!", [
                "at least one lower case character"
            ]),
        ]
    )
    def test_various_invalid_passwords(self, password, expected_errors):
        # Arrange/Act
        result = validate_password(password)
        # Assert
        if expected_errors:
            assert result[0] == "error"
            assert "password" in result[1]
            for err in expected_errors:
                assert err in result[1]["password"]
        else:
            assert result[0] == "ok"
            assert result[1] == {"password": password}

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "Abcdefghijk1L",
            "A1b2c3d4e5f6g7",
            "Password123!",
            "ValidPassword_1",
            "A" * 11 + "bC1",  # 14 chars, meets all
            "aB1!aB1!aB1!",
            "Zyxwvutsrqp1!",
            "A" * 35 + "b1C" + "!" * 33,  # 72 chars, meets all
        ]
    )
    def test_valid_passwords(self, password):
        # Arrange/Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_multiple_errors_accumulate(self):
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

    def test_all_errors_for_empty_string(self):
        # Arrange
        password = ""
        # Act
        result = validate_password(password)
        # Assert
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_maximum_length_boundary(self):
        # Arrange
        password = "A" * 70 + "b1"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_above_maximum_length(self):
        # Arrange
        password = "A" * 73
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be at most 72 character(s)" in result[1]["password"]

    @pytest.mark.parametrize(
        "password",
        [
            "A" * 12,  # Only uppercase, too short for complexity
            "a" * 12,  # Only lowercase
            "1" * 12,  # Only digit
            "!" * 12,  # Only punctuation
        ]
    )
    def test_passwords_with_only_one_character_type(self, password):
        # Arrange/Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"] or \
               "at least one upper case character" in result[1]["password"] or \
               "at least one digit or punctuation character" in result[1]["password"]

    def test_password_with_all_required_types_at_edges(self):
        # Arrange
        password = "a" + "B" + "1" + "x" * 9  # 12 chars, has lower, upper, digit
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})