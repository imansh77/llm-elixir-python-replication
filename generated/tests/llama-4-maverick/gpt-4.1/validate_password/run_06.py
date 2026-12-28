# test_validate_password.py
import pytest
from implementation import validate_password

def test_validate_password_none():
    result = validate_password(None)
    assert result == ('error', {'password': ["can't be blank"]})

def test_validate_password_empty_string():
    result = validate_password('')
    assert result == ('error', {'password': ["can't be blank"]})

def test_validate_password_non_string():
    result = validate_password(12345)
    assert result == ('error', {'password': ["can't be blank"]})

def test_validate_password_too_short():
    result = validate_password('Short1!')
    assert result == ('error', {'password': ['should be at least 12 character(s)']})

def test_validate_password_too_long():
    long_password = 'a' * 73
    result = validate_password(long_password)
    assert result == ('error', {'password': ['should be at most 72 character(s)']})

def test_validate_password_missing_lowercase():
    result = validate_password('STRONGPASSWORD1!')
    assert result == ('error', {'password': ['at least one lower case character']})

def test_validate_password_missing_uppercase():
    result = validate_password('weakpassword1!')
    assert result == ('error', {'password': ['at least one upper case character']})

def test_validate_password_missing_digit_or_punctuation():
    result = validate_password('WeakPassword')
    assert result == ('error', {'password': ['at least one digit or punctuation character']})

def test_validate_password_multiple_errors():
    result = validate_password('weak')
    expected_errors = [
        'should be at least 12 character(s)',
        'at least one upper case character',
        'at least one digit or punctuation character'
    ]
    assert result == ('error', {'password': expected_errors})

def test_validate_password_valid():
    password = 'StrongP@ssw0rd!'
    result = validate_password(password)
    assert result == ('ok', {'password': password})

def test_validate_password_valid_with_punctuation():
    password = 'StrongP@ssw!rd'
    result = validate_password(password)
    assert result == ('ok', {'password': password})

def test_validate_password_valid_with_digit():
    password = 'StrongP@ssw0rd'
    result = validate_password(password)
    assert result == ('ok', {'password': password})