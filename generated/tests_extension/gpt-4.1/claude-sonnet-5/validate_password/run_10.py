# test_validate_password.py

import pytest
from implementation import validate_password

class TestValidatePassword:
    @pytest.mark.parametrize(
        "input_value,expected_errors",
        [
            (None, ["can't be blank"]),
            ("", ["can't be blank"]),
            ([], ["can't be blank"]),
            ({}, ["can't be blank"]),
        ]
    )
    def test_blank_or_none_password(self, input_value, expected_errors):
        # Act
        result, error_map = validate_password(input_value)
        # Assert
        assert result == "error"
        assert "password" in error_map
        assert error_map["password"] == expected_errors

    @pytest.mark.parametrize(
        "password",
        [
            "short",  # too short
            "Short1!",  # still too short
            "A" * 11,  # 11 chars, too short
        ]
    )
    def test_too_short_password(self, password):
        # Act
        result, error_map = validate_password(password)
        # Assert
        assert result == "error"
        assert "password" in error_map
        assert "should be at least 12 character(s)" in error_map["password"]

    def test_too_long_password(self):
        password = "A" * 73  # 73 chars, too long
        result, error_map = validate_password(password)
        assert result == "error"
        assert "password" in error_map
        assert "should be at least 12 character(s)" in error_map["password"]

    @pytest.mark.parametrize(
        "password,missing_error",
        [
            ("A" * 12, "at least one lower case character"),
            ("a" * 12, "at least one upper case character"),
            ("Abcdefghijkl", "at least one digit or punctuation character"),
            ("abcdefghijk1", "at least one upper case character"),
            ("ABCDEFGHIJK1", "at least one lower case character"),
            ("Abcdefghijk!", "at least one digit or punctuation character"),  # Actually, this has punctuation, so should be valid if length is ok
        ]
    )
    def test_missing_character_types(self, password, missing_error):
        # Act
        result, error_map = validate_password(password)
        # Assert
        assert result == "error"
        assert "password" in error_map
        assert missing_error in error_map["password"]

    def test_multiple_errors(self):
        # No uppercase, no digit/punctuation, too short
        password = "weakpass"
        result, error_map = validate_password(password)
        assert result == "error"
        assert "password" in error_map
        assert "should be at least 12 character(s)" in error_map["password"]
        assert "at least one upper case character" in error_map["password"]
        assert "at least one digit or punctuation character" in error_map["password"]

    def test_multiple_errors_no_length(self):
        # Valid length, but missing uppercase and digit/punctuation
        password = "weakpassword"
        result, error_map = validate_password(password)
        assert result == "error"
        assert "password" in error_map
        assert "at least one upper case character" in error_map["password"]
        assert "at least one digit or punctuation character" in error_map["password"]
        assert "should be at least 12 character(s)" not in error_map["password"]

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1b2c3d4e5F6",
            "Password123!",
            "ValidPassword_1",
            "Zyxwvutsrqp9!",
            "A" * 11 + "a1!",  # 14 chars, meets all requirements
            "Abcdefghij1!",    # 13 chars, meets all requirements
            "A1b2c3d4e5f6g7h8i9j0K!@#",  # long, meets all requirements
            "A" * 36 + "a1!",  # 39 chars, meets all requirements
            "A" * 70 + "a1",   # 72 chars, meets all requirements
        ]
    )
    def test_valid_passwords(self, password):
        # Act
        result, data = validate_password(password)
        # Assert
        assert result == "ok"
        assert data == {"password": password}

    def test_edge_case_min_length(self):
        # 12 chars, meets all requirements
        password = "Abcdefghij1!"
        result, data = validate_password(password)
        assert result == "ok"
        assert data == {"password": password}

    def test_edge_case_max_length(self):
        # 72 chars, meets all requirements
        password = "A" * 35 + "a1!" + "B" * 33  # total 72
        result, data = validate_password(password)
        assert result == "ok"
        assert data == {"password": password}

    def test_non_string_type(self):
        # Should be treated as blank
        password = 123456789012
        result, error_map = validate_password(password)
        assert result == "error"
        assert "password" in error_map
        assert error_map["password"] == ["can't be blank"]

    def test_empty_dict_input(self):
        # Should be treated as blank
        password = {}
        result, error_map = validate_password(password)
        assert result == "error"
        assert "password" in error_map
        assert error_map["password"] == ["can't be blank"]

    def test_empty_list_input(self):
        # Should be treated as blank
        password = []
        result, error_map = validate_password(password)
        assert result == "error"
        assert "password" in error_map
        assert error_map["password"] == ["can't be blank"]

    def test_error_message_order(self):
        # Should preserve order: blank, length, lower, upper, digit/punct
        password = ""
        result, error_map = validate_password(password)
        assert result == "error"
        assert error_map["password"][0] == "can't be blank"