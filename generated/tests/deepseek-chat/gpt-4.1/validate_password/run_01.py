import pytest
from implementation import validate_password

def test_validate_password_missing():
    result = validate_password(None)
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_empty_string():
    result = validate_password('')
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_too_short():
    result = validate_password("Short1!")
    assert result == ("error", {"password": ["should be at least 12 character(s)"]})

def test_validate_password_too_long():
    long_password = "a" * 73
    result = validate_password(long_password)
    assert result == ("error", {"password": ["should be at most 72 character(s)"]})

def test_validate_password_no_lowercase():
    result = validate_password("ALLUPPERCASE1!")
    assert result == ("error", {"password": ["at least one lower case character"]})

def test_validate_password_no_uppercase():
    result = validate_password("alllowercase1!")
    assert result == ("error", {"password": ["at least one upper case character"]})

def test_validate_password_no_digit_or_punctuation():
    result = validate_password("NoDigitsOrPunctuation")
    assert result == ("error", {"password": ["at least one digit or punctuation character"]})

def test_validate_password_multiple_errors():
    result = validate_password("weak")
    assert result == ("error", {
        "password": [
            "should be at least 12 character(s)",
            "at least one upper case character",
            "at least one digit or punctuation character"
        ]
    })

def test_validate_password_valid():
    strong_password = "StrongP@ssw0rd!"
    result = validate_password(strong_password)
    assert result == ("ok", {"password": strong_password})

def test_validate_password_valid_edge_case_min_length():
    password = "ValidPass1!"
    result = validate_password(password)
    assert result == ("ok", {"password": password})

def test_validate_password_valid_edge_case_max_length():
    password = "a" * 72
    result = validate_password(password)
    assert result == ("ok", {"password": password})