# test_implementation.py
from implementation import validate_password
import pytest

def test_validate_password_missing():
    result = validate_password(None)
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_too_short():
    password = "Short1!"
    result = validate_password(password)
    assert result[0] == "error"
    assert "should be at least 12 character(s) and at most 72 character(s)" in result[1]["password"]

def test_validate_password_too_long():
    password = "a" * 73 + "1!"
    result = validate_password(password)
    assert result[0] == "error"
    assert "should be at least 12 character(s) and at most 72 character(s)" in result[1]["password"]

def test_validate_password_no_lowercase():
    password = "ALLCAPS1!"
    result = validate_password(password)
    assert result[0] == "error"
    assert "at least one lower case character" in result[1]["password"]

def test_validate_password_no_uppercase():
    password = "alllower1!"
    result = validate_password(alllower1!)
    assert result[0] == "error"
    assert "at least one upper case character" in result[1]["password"]

def test_validate_password_no_digit_or_punctuation():
    password = "NoDigitOrPunct"
    result = validate_password(password)
    assert result[0] == "error"
    assert "at least one digit or punctuation character" in result[1]["password"]

def test_validate_password_multiple_errors():
    password = "weak"
    result = validate_password(password)
    assert result[0] == "error"
    errors = result[1]["password"]
    assert "should be at least 12 character(s) and at most 72 character(s)" in errors
    assert "at least one upper case character" in errors
    assert "at least one digit or punctuation character" in errors

def test_validate_password_valid():
    password = "StrongP@ssw0rd!"
    result = validate_password(password)
    assert result == ("ok", {"password": password})

def test_validate_password_length_valid():
    password = "a" * 12 + "1!"
    result = validate_password(password)
    assert result[0] == "ok"

def test_validate_password_length_max_valid():
    password = "aA1!" + "a" * 68
    result = validate_password(password)
    assert result[0] == "ok"

def test_validate_password_digit_valid():
    password = "StrongP@ssword1"
    result = validate_password(password)
    assert result[0] == "ok"

def test_validate_password_punctuation_valid():
    password = "StrongP@ssword!"
    result = validate_password(password)
    assert result[0] == "ok"

@pytest.mark.parametrize("password", ["StrongP@ssw0rd!", "AnotherS1!", "ValidP@ssw0rd"])
def test_validate_password_various_valid(password):
    result = validate_password(password)
    assert result == ("ok", {"password": password})