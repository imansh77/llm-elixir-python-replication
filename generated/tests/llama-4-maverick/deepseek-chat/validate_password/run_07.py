# test_implementation.py
import pytest
from implementation import validate_password

def test_validate_password_none():
    result = validate_password(None)
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_too_short():
    result = validate_password("Short1!")
    assert "should be at least 12 character(s) and at most 72" in result[1]["password"]
    assert result[0] == "error"

def test_validate_password_too_long():
    long_password = "a" * 73
    result = validate_password(long_password)
    assert "should be at least 12 character(s) and at most 72" in result[1]["password"]
    assert result[0] == "error"

def test_validate_password_missing_lowercase():
    result = validate_password("STRONGP@SSW0RD!")
    assert "at least one lower case character" in result[1]["password"]
    assert result[0] == "error"

def test_validate_password_missing_uppercase():
    result = validate_password("strongp@ssw0rd!")
    assert "at least one upper case character" in result[1]["password"]
    assert result[0] == "error"

def test_validate_password_missing_digit_or_punctuation():
    result = validate_password("StrongPassword")
    assert "at least one digit or punctuation character" in result[1]["password"]
    assert result[0] == "error"

def test_validate_password_multiple_errors():
    result = validate_password("weak")
    assert "should be at least 12 character(s) and at most 72" in result[1]["password"]
    assert "at least one upper case character" in result[1]["password"]
    assert "at least one digit or punctuation character" in result[1]["password"]
    assert result[0] == "error"

def test_validate_password_valid():
    password = "StrongP@ssw0rd!"
    result = validate_password(password)
    assert result == ("ok", {"password": password})

def test_validate_password_length_valid():
    password = "a" * 12
    result = validate_password(password)
    assert result[0] == "ok"

def test_validate_password_length_max_valid():
    password = "a" * 72
    result = validate_password(password)
    assert result[0] == "ok"

@pytest.mark.parametrize("password", ["StrongP@ssw0rd!", "P@ssw0rdStrong!", "Str0ngP@ssword!"])
def test_validate_password_various_valid(password):
    result = validate_password(password)
    assert result[0] == "ok"
    assert result[1]["password"] == password