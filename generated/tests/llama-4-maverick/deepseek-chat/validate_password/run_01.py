# test_implementation.py
import pytest
from implementation import validate_password

def test_validate_password_none():
    result = validate_password(None)
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_not_string():
    result = validate_password(123)
    assert result == ("error", {"password": ["must be a string"]})

def test_validate_password_too_short():
    result = validate_password("short")
    expected_errors = ["should be at least 12 character(s)", "at least one upper case character", "at least one digit or punctuation character"]
    assert result[0] == "error"
    assert result[1]["password"] == expected_errors

def test_validate_password_too_long():
    long_password = "a" * 73
    result = validate_password(long_password)
    expected_errors = ["should be at most 72 character(s)"]
    assert result[0] == "error"
    assert result[1]["password"] == expected_errors

def test_validate_password_missing_lowercase():
    result = validate_password("STRONGPASSWORD1!")
    expected_errors = ["at least one lower case character"]
    assert result[0] == "error"
    assert result[1]["password"] == expected_errors

def test_validate_password_missing_uppercase():
    result = validate_password("weakpassword1!")
    expected_errors = ["at least one upper case character"]
    assert result[0] == "error"
    assert result[1]["password"] == expected_errors

def test_validate_password_missing_digit_or_punctuation():
    result = validate_password("WeakPassword")
    expected_errors = ["at least one digit or punctuation character"]
    assert result[0] == "error"
    assert result[1]["password"] == expected_errors

def test_validate_password_multiple_errors():
    result = validate_password("weak")
    expected_errors = ["should be at least 12 character(s)", "at least one upper case character", "at least one digit or punctuation character"]
    assert result[0] == "error"
    assert result[1]["password"] == expected_errors

def test_validate_password_valid():
    password = "StrongP@ssw0rd!"
    result = validate_password(password)
    assert result == ("ok", {"password": password})

@pytest.mark.parametrize("valid_password", [
    "StrongP@ssw0rd!",
    "P@ssw0rd!Strong",
    "Str0ngP@ssword!",
])
def test_validate_password_valid_multiple(valid_password):
    result = validate_password(valid_password)
    assert result == ("ok", {"password": valid_password})

def test_validate_password_length_edge_cases():
    min_length_password = "aA1" + "a" * 9
    max_length_password = "aA1" + "a" * 69
    result_min = validate_password(min_length_password)
    result_max = validate_password(max_length_password)
    assert result_min == ("ok", {"password": min_length_password})
    assert result_max == ("ok", {"password": max_length_password})