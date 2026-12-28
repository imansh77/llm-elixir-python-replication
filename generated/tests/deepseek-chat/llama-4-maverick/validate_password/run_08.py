import pytest
from implementation import validate_password

class TestValidatePassword:
    @pytest.mark.parametrize("password,expected", [
        (None, ("error", {"password": ["can't be blank"]})),
        ("", ("error", {"password": ["should be at least 12 character(s)"]})),
        (123, ("error", {"password": ["must be a string"]})),
    ])
    def test_invalid_inputs(self, password, expected):
        assert validate_password(password) == expected

    @pytest.mark.parametrize("password,expected", [
        ("short", ("error", {"password": ["should be at least 12 character(s)"]})),
        ("a" * 73, ("error", {"password": ["should be at most 72 character(s)"]})),
    ])
    def test_password_length_validation(self, password, expected):
        assert validate_password(password) == expected

    @pytest.mark.parametrize("password,expected", [
        ("alllowercase12!", ("error", {"password": ["at least one upper case character"]})),
        ("ALLUPPERCASE12!", ("error", {"password": ["at least one lower case character"]})),
        ("MixedCaseButNoSpecials", ("error", {"password": ["at least one digit or punctuation character"]})),
    ])
    def test_password_complexity_validation(self, password, expected):
        assert validate_password(password) == expected

    @pytest.mark.parametrize("password,expected", [
        ("MixedCase123!", ("ok", {"password": "MixedCase123!"})),
        ("AnotherValidP@ssw0rd", ("ok", {"password": "AnotherValidP@ssw0rd"})),
        ("A"*12 + "b" + "1" + "!", ("ok", {"password": "A"*12 + "b" + "1" + "!"})),
    ])
    def test_valid_passwords(self, password, expected):
        assert validate_password(password) == expected

    def test_multiple_errors(self):
        result = validate_password("weak")
        assert result[0] == "error"
        assert len(result[1]["password"]) == 4
        assert "should be at least 12 character(s)" in result[1]["password"]
        assert "at least one upper case character" in result[1]["password"]
        assert "at least one lower case character" in result[1]["password"]
        assert "at least one digit or punctuation character" in result[1]["password"]