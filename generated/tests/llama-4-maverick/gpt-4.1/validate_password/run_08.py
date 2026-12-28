# test_implementation.py
import pytest
from implementation import validate_password

def test_validate_password_none():
    result = validate_password(None)
    assert result == ('error', {'password': ["can't be blank"]})

def test_validate_password_empty_string():
    result = validate_password('')
    assert result == ('error', {'password': ["can't be blank"]})

def test_validate_password_whitespace():
    result = validate_password('   ')
    assert result == ('error', {'password': ["can't be blank"]})

def test_validate_password_too_short():
    result = validate_password('Short1!')
    assert result == ('error', {'password': ['should be at least 12 character(s)', 'at least one upper case character']})

def test_validate_password_too_long():
    long_password = 'a' * 73
    result = validate_password(long_password)
    assert result == ('error', {'password': ['should be at most 72 character(s)']})

def test_validate_password_missing_lowercase():
    result = validate_password('ALLCAPS1!')
    assert result == ('error', {'password': ['at least one lower case character']})

def test_validate_password_missing_uppercase():
    result = validate_password('alllower1!')
    assert result == ('error', {'password': ['at least one upper case character']})

def test_validate_password_missing_digit_or_punctuation():
    result = validate_password('NoDigitOrPunct')
    assert result == ('error', {'password': ['at least one digit or punctuation character']})

def test_validate_password_multiple_errors():
    result = validate_password('short')
    assert result == ('error', {'password': ['should be at least 12 character(s)', 'at least one upper case character', 'at least one digit or punctuation character']})

def test_validate_password_valid():
    password = 'StrongP@ssw0rd!'
    result = validate_password(password)
    assert result == ('ok', {'password': password})

def test_validate_password_valid_with_punctuation():
    password = 'ValidP@ssw0rd!'
    result = validate_password(password)
    assert result == ('ok', {'password': password})

def test_validate_password_valid_with_digit():
    password = 'ValidPassword1'
    result = validate_password(password)
    assert result == ('ok', {'password': password})

@pytest.mark.parametrize("password", [
    'StrongP@ssw0rd!',
    'ValidP@ssw0rd!',
    'ValidPassword1',
    'P@ssw0rdStrong12',
])
def test_validate_password_valid_cases(password):
    result = validate_password(password)
    assert result == ('ok', {'password': password})

@pytest.mark.parametrize("password, expected_errors", [
    (None, ["can't be blank"]),
    ('', ["can't be blank"]),
    ('   ', ["can't be blank"]),
    ('Short1!', ['should be at least 12 character(s)', 'at least one upper case character']),
    ('a' * 73, ['should be at most 72 character(s)']),
    ('ALLCAPS1!', ['at least one lower case character']),
    ('alllower1!', ['at least one upper case character']),
    ('NoDigitOrPunct', ['at least one digit or punctuation character']),
    ('short', ['should be at least 12 character(s)', 'at least one upper case character', 'at least one digit or punctuation character']),
])
def test_validate_password_error_cases(password, expected_errors):
    result = validate_password(password)
    assert result == ('error', {'password': expected_errors})