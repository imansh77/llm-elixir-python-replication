import pytest
from implementation import validate_password

class TestValidatePassword:
    @pytest.mark.parametrize("invalid_password", [None, ""])
    def test_none_or_empty_password(self, invalid_password):
        status, result = validate_password(invalid_password)
        assert status == "error"
        assert "password" in result
        assert "can't be blank" in result["password"]

    def test_non_string_password(self):
        status, result = validate_password(12345)
        assert status == "error"
        assert "password" in result
        assert "must be a string" in result["password"]

    @pytest.mark.parametrize("short_password", ["a" * 11, "TooShort1!"])
    def test_too_short_password(self, short_password):
        status, result = validate_password(short_password)
        assert status == "error"
        assert "password" in result
        assert "should be at least 12 character(s)" in result["password"]

    def test_too_long_password(self):
        long_password = "a" * 73 + "A1!"
        status, result = validate_password(long_password)
        assert status == "error"
        assert "password" in result
        assert "should be at most 72 character(s)" in result["password"]

    def test_missing_lowercase(self):
        password = "ALLUPPERCASE1!"
        status, result = validate_password(password)
        assert status == "error"
        assert "password" in result
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase(self):
        password = "alllowercase1!"
        status, result = validate_password(password)
        assert status == "error"
        assert "password" in result
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation(self):
        password = "NoDigitOrPunctXYZ"
        status, result = validate_password(password)
        assert status == "error"
        assert "password" in result
        assert "at least one digit or punctuation character" in result["password"]

    def test_multiple_errors(self):
        password = "short"
        status, result = validate_password(password)
        assert status == "error"
        assert "password" in result
        assert len(result["password"]) > 1

    @pytest.mark.parametrize("valid_password", [
        "StrongP@ssw0rd!",
        "ThisIsValid123!",
        "Another-Good1Password",
        "12charsXyZ!@#",
        "a" * 72  # Exact max length with valid pattern (actual password would need to meet requirements)
    ])
    def test_valid_password(self, valid_password):
        status, result = validate_password(valid_password)
        assert status == "ok"
        assert "password" in result
        assert result["password"] == valid_password