# test_implementation.py
from implementation import validate_password

def test_validate_password_missing():
    result = validate_password(None)
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_too_short():
    result = validate_password("Short1!")
    assert result[0] == "error"
    assert "should be between 12 and 72 character(s)" in result[1]["password"]

def test_validate_password_too_long():
    long_password = "a" * 73
    result = validate_password(long_password)
    assert result[0] == "error"
    assert "should be between 12 and 72 character(s)" in result[1]["password"]

def test_validate_password_no_lowercase():
    result = validate_password("ALLCAPS1!")
    assert result[0] == "error"
    assert "at least one lower case character" in result[1]["password"]

def test_validate_password_no_uppercase():
    result = validate_password("alllower1!")
    assert result[0] == "error"
    assert "at least one upper case character" in result[1]["password"]

def test_validate_password_no_digit_or_punctuation():
    result = validate_password("NoDigitOrPunctuation")
    assert result[0] == "error"
    assert "at least one digit or punctuation character" in result[1]["password"]

def test_validate_password_multiple_errors():
    result = validate_password("short")
    assert result[0] == "error"
    errors = result[1]["password"]
    assert "should be between 12 and 72 character(s)" in errors
    assert "at least one upper case character" in errors
    assert "at least one digit or punctuation character" in errors

def test_validate_password_valid():
    password = "StrongP@ssw0rd!"
    result = validate_password(password)
    assert result == ("ok", {"password": password})

def test_validate_password_length_valid():
    min_password = "a" * 12
    max_password = "a" * 72
    assert validate_password(min_password)[0] == "ok"
    assert validate_password(max_password)[0] == "ok"

def test_validate_password_character_types_valid():
    password_with_digit = "ValidP@ssw0rd"
    password_with_punctuation = "ValidP@ssword!"
    assert validate_password(password_with_digit)[0] == "ok"
    assert validate_password(password_with_punctuation)[0] == "ok"