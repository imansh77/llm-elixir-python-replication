# test_implementation.py
from implementation import validate_password

def test_validate_password_missing():
    result = validate_password(None)
    assert result == ('error', {'password': ["can't be blank"]})

def test_validate_password_not_string():
    result = validate_password(123)
    assert result == ('error', {'password': ["must be a string"]})

def test_validate_password_too_short():
    result = validate_password('Short1!')
    assert result[0] == 'error'
    assert 'should be between 12 and 72 character(s)' in result[1]['password']

def test_validate_password_too_long():
    long_password = 'a' * 73
    result = validate_password(long_password)
    assert result[0] == 'error'
    assert 'should be between 12 and 72 character(s)' in result[1]['password']

def test_validate_password_no_lowercase():
    result = validate_password('ALLCAPS1!')
    assert result[0] == 'error'
    assert 'at least one lower case character' in result[1]['password']

def test_validate_password_no_uppercase():
    result = validate_password('alllower1!')
    assert result[0] == 'error'
    assert 'at least one upper case character' in result[1]['password']

def test_validate_password_no_digit_or_punctuation():
    result = validate_password('NoDigitOrPunct')
    assert result[0] == 'error'
    assert 'at least one digit or punctuation character' in result[1]['password']

def test_validate_password_multiple_errors():
    result = validate_password('short')
    assert result[0] == 'error'
    assert 'should be between 12 and 72 character(s)' in result[1]['password']
    assert 'at least one upper case character' in result[1]['password']
    assert 'at least one digit or punctuation character' in result[1]['password']

def test_validate_password_valid():
    password = 'StrongP@ssw0rd!'
    result = validate_password(password)
    assert result == ('ok', {'password': password})

def test_validate_password_length_edge_cases():
    min_length_password = 'a' * 12
    max_length_password = 'a' * 72
    result_min = validate_password(min_length_password)
    result_max = validate_password(max_length_password)
    assert result_min[0] == 'ok'
    assert result_max[0] == 'ok'