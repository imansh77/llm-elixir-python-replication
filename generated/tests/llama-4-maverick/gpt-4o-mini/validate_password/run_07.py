# test_implementation.py
import pytest
from implementation import validate_password

def test_validate_password_none():
    result = validate_password(None)
    assert result == ('error', {'password': ["can't be blank"]})

def test_validate_password_not_string():
    result = validate_password(123)
    assert result == ('error', {'password': ["must be a string"]})

def test_validate_password_too_short():
    result = validate_password('Short1!')
    assert result == ('error', {'password': ['should be between 12 and 72 character(s)']})

def test_validate_password_too_long():
    result = validate_password('a' * 73 + '1!')
    assert result == ('error', {'password': ['should be between 12 and 72 character(s)']})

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

class TestValidatePasswordEdgeCases:
    @pytest.mark.parametrize("password", ['a' * 12, 'a' * 72])
    def test_validate_password_length_edge_cases(self, password):
        result = validate_password(password + '1!A')
        assert result[0] == 'ok'

    @pytest.mark.parametrize("password", [
        'StrongP@ssw0rd1',  # missing punctuation
        'StrongPassword!',  # missing digit
        'StrongP@ssword1',  # missing lowercase
        'strongP@ssw0rd!'   # missing uppercase
    ])
    def test_validate_password_character_type_edge_cases(self, password):
        result = validate_password(password.lower() if 'strong' not in password else password.upper())
        assert result[0] == 'error'

def test_validate_password_valid_with_punctuation():
    password = 'StrongP@ssw!rd'
    result = validate_password(password)
    assert result == ('ok', {'password': password})

def test_validate_password_valid_with_digit():
    password = 'StrongP@ssw0rd'
    result = validate_password(password)
    assert result == ('ok', {'password': password})