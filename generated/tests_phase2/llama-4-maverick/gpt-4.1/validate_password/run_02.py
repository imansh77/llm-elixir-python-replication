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
    assert result[0] == 'error'
    assert 'should be at least 12 character(s)' in result[1]['password']

def test_validate_password_too_long():
    long_password = 'a' * 73
    result = validate_password(long_password)
    assert result[0] == 'error'
    assert 'should be at most 72 character(s)' in result[1]['password']

def test_validate_password_missing_lowercase():
    result = validate_password('ALLCAPS1!')
    assert result[0] == 'error'
    assert 'at least one lower case character' in result[1]['password']

def test_validate_password_missing_uppercase():
    result = validate_password('alllower1!')
    assert result[0] == 'error'
    assert 'at least one upper case character' in result[1]['password']

def test_validate_password_missing_digit_or_punctuation():
    result = validate_password('NoDigitOrPunct')
    assert result[0] == 'error'
    assert 'at least one digit or punctuation character' in result[1]['password']

def test_validate_password_multiple_errors():
    result = validate_password('short')
    assert result[0] == 'error'
    assert len(result[1]['password']) > 1

def test_validate_password_valid():
    password = 'StrongP@ssw0rd!'
    result = validate_password(password)
    assert result == ('ok', {'password': password})

class TestValidatePasswordEdgeCases:
    def test_min_length(self):
        password = 'a' * 12
        result = validate_password(password)
        assert result[0] == 'error'
        assert 'at least one upper case character' in result[1]['password']
        assert 'at least one digit or punctuation character' in result[1]['password']

    def test_max_length(self):
        password = 'a' * 72
        result = validate_password(password)
        assert result[0] == 'error'
        assert 'at least one upper case character' in result[1]['password']
        assert 'at least one digit or punctuation character' in result[1]['password']

    def test_just_meets_requirements(self):
        password = 'Aa1!' + 'a' * 8
        result = validate_password(password)
        assert result == ('ok', {'password': password})