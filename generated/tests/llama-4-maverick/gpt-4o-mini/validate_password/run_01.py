# test_implementation.py
import pytest
from implementation import validate_password

def test_validate_password_none():
    result = validate_password(None)
    assert result == ('error', {'password': ["can't be blank"]})

def test_validate_password_not_string():
    result = validate_password(12345)
    assert result == ('error', {'password': ["must be a string"]})

def test_validate_password_too_short():
    result = validate_password('Short1!')
    assert result == ('error', {'password': ['should be between 12 and 72 character(s)']})

def test_validate_password_too_long():
    long_password = 'a' * 73
    result = validate_password(long_password)
    assert result == ('error', {'password': ['should be between 12 and 72 character(s)']})

def test_validate_password_missing_lowercase():
    result = validate_password('STRONGP@SSW0RD!')
    assert result == ('error', {'password': ['at least one lower case character']})

def test_validate_password_missing_uppercase():
    result = validate_password('strongp@ssw0rd!')
    assert result == ('error', {'password': ['at least one upper case character']})

def test_validate_password_missing_digit_or_punctuation():
    result = validate_password('StrongPassword')
    assert result == ('error', {'password': ['at least one digit or punctuation character']})

def test_validate_password_multiple_errors():
    result = validate_password('weak')
    expected_errors = [
        'should be between 12 and 72 character(s)',
        'at least one upper case character',
        'at least one digit or punctuation character'
    ]
    assert result[0] == 'error'
    assert 'password' in result[1]
    assert sorted(result[1]['password']) == sorted(expected_errors)

def test_validate_password_valid():
    password = 'StrongP@ssw0rd!'
    result = validate_password(password)
    assert result == ('ok', {'password': password})

@pytest.mark.parametrize("password", [
    'StrongP@ssw0rd!',
    'P@ssw0rdStrong!',
    'AnotherStrongP@ssw0rd123!'
])
def test_validate_password_various_valid_passwords(password):
    result = validate_password(password)
    assert result == ('ok', {'password': password})