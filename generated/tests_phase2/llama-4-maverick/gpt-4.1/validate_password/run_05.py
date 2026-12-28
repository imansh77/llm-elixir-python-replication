# test_implementation.py
from implementation import validate_password

def test_validate_password_missing():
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

def test_validate_password_no_lowercase():
    result = validate_password('ALLCAPS1!')
    assert result == ('error', {'password': ['at least one lower case character']})

def test_validate_password_no_uppercase():
    result = validate_password('alllower1!')
    assert result == ('error', {'password': ['at least one upper case character']})

def test_validate_password_no_digit_or_punctuation():
    result = validate_password('NoDigitOrPunctuation')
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
    password = 'ValidP@ssw0rd!'
    result = validate_password(password)
    assert result == ('ok', {'password': password})

def test_validate_password_valid_with_digit():
    password = 'ValidPassword1'
    result = validate_password('ValidP@ssw0rd1')
    assert result[0] == 'ok'
    assert result[1]['password'] == 'ValidP@ssw0rd1'