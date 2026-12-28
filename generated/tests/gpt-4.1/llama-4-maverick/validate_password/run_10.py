# test_validate_password.py

import pytest
from implementation import validate_password

class TestValidatePassword:
    @pytest.mark.parametrize(
        "password,expected",
        [
            # None password
            (None, ("error", {"password": ["can't be blank"]})),
            # Empty string (should fail length and all complexity)
            ("", (
                "error",
                {
                    "password": [
                        "should be between 12 and 72 character(s)",
                        "at least one lower case character",
                        "at least one upper case character",
                        "at least one digit or punctuation character"
                    ]
                }
            )),
            # Too short, but has all complexity
            ("Abcdef1!x", (
                "error",
                {
                    "password": [
                        "should be between 12 and 72 character(s)"
                    ]
                }
            )),
            # Too long (73 chars), but has all complexity
            ("A" * 36 + "b" * 36 + "1", (
                "error",
                {
                    "password": [
                        "should be between 12 and 72 character(s)"
                    ]
                }
            )),
            # No lowercase
            ("ABCDEFGHIJKL1!", (
                "error",
                {
                    "password": [
                        "at least one lower case character"
                    ]
                }
            )),
            # No uppercase
            ("abcdefghijkl1!", (
                "error",
                {
                    "password": [
                        "at least one upper case character"
                    ]
                }
            )),
            # No digit or punctuation
            ("Abcdefghijklmn", (
                "error",
                {
                    "password": [
                        "at least one digit or punctuation character"
                    ]
                }
            )),
            # No uppercase and no digit/punctuation
            ("weakpasswords", (
                "error",
                {
                    "password": [
                        "at least one upper case character",
                        "at least one digit or punctuation character"
                    ]
                }
            )),
            # No lowercase and no digit/punctuation
            ("WEAKPASSWORDS", (
                "error",
                {
                    "password": [
                        "at least one lower case character",
                        "at least one digit or punctuation character"
                    ]
                }
            )),
            # No lowercase and no uppercase
            ("1234567890!@#", (
                "error",
                {
                    "password": [
                        "at least one lower case character",
                        "at least one upper case character"
                    ]
                }
            )),
            # All requirements met, minimal length
            ("Abcdefghij1!", ("ok", {"password": "Abcdefghij1!"})),
            # All requirements met, maximal length
            ("A" * 35 + "b" * 35 + "1", ("ok", {"password": "A" * 35 + "b" * 35 + "1"})),
            # All requirements met, typical strong password
            ("StrongP@ssw0rd!", ("ok", {"password": "StrongP@ssw0rd!"})),
            # All requirements met, punctuation instead of digit
            ("PasswordWith!@#", ("ok", {"password": "PasswordWith!@#"})),
            # All requirements met, digit instead of punctuation
            ("PasswordWith123", ("ok", {"password": "PasswordWith123"})),
        ]
    )
    def test_validate_password_various_cases(self, password, expected):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        assert result == expected

    def test_multiple_errors_returned(self):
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
        assert "at least one lower case character" not in errors  # 'short' has lowercase

    @pytest.mark.parametrize(
        "password",
        [
            "A" * 12,  # Only uppercase, no lowercase, no digit/punct
            "a" * 12,  # Only lowercase, no uppercase, no digit/punct
            "1" * 12,  # Only digit, no upper/lower
            "!@#$%^&*()_+",  # Only punctuation, no upper/lower
        ]
    )
    def test_missing_multiple_character_types(self, password):
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        errors = result[1]["password"]
        # Should always have at least two errors for these cases
        assert len(errors) >= 2

    def test_password_exactly_72_characters(self):
        # Arrange
        password = "A" * 36 + "b" * 35 + "1"  # 72 chars, meets all requirements
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_just_below_minimum_length(self):
        # Arrange
        password = "Abcdef1!xyz"  # 11 chars
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    def test_password_just_above_maximum_length(self):
        # Arrange
        password = "A" * 36 + "b" * 36 + "1x"  # 74 chars
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    def test_password_with_all_required_types_and_edge_punctuation(self):
        # Arrange
        password = "aA1!@#$%^&*_xYz"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})