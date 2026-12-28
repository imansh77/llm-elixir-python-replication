# test_implementation.py
from implementation import validate_password

def test_validate_password_missing():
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
    assert result[0] == 'error'
    assert 'should be at least 12 character(s)' in result[1]['password']

def test_validate_password_too_long():
    long_password = 'a' * 73
    result = validate_password(long_password)
    assert result[0] == 'error'
    assert 'should be at most 72 character(s)' in result[1]['password']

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
    errors = result[1]['password']
    assert 'should be at least 12 character(s)' in errors
    assert 'at least one upper case character' in errors
    assert 'at least one digit or punctuation character' in errors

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
    assert result[0] == 'ok'
    assert result[1]['password'] == password

class TestValidatePasswordEdgeCases:
    def test_non_string_input(self):
        result = validate_password(12345)
        assert result == ('error', {'password': ["can't be blank"]})

    def test_password_with_only_whitespace_and_valid_chars(self):
        password = '   P@ssw0rd!   '
        result = validate_password(password)
        assert result == ('ok', {'password': password})

    def test_password_at_min_length(self):
        password = 'aA1' + 'a' * 9
        result = validate_password(password)
        assert result == ('ok', {'password': password})

    def test_password_at_max_length(self):
        password = 'aA1' + 'a' * 69
        result = validate_password(password)
        assert result == ('ok', {'password': password})