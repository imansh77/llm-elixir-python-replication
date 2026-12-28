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
    assert result[0] == 'error'
    assert 'should be between 12 and 72 character(s)' in result[1]['password']

def test_validate_password_too_long():
    long_password = 'a' * 73
    result = validate_password(long_password)
    assert result[0] == 'error'
    assert 'should be between 12 and 72 character(s)' in result[1]['password']

def test_validate_password_missing_lowercase():
    result = validate_password('STRONGP@SSW0RD!')
    assert result[0] == 'error'
    assert 'at least one lower case character' in result[1]['password']

def test_validate_password_missing_uppercase():
    result = validate_password('strongp@ssw0rd!')
    assert result[0] == 'error'
    assert 'at least one upper case character' in result[1]['password']

def test_validate_password_missing_digit_or_punctuation():
    result = validate_password('StrongPassword')
    assert result[0] == 'error'
    assert 'at least one digit or punctuation character' in result[1]['password']

def test_validate_password_multiple_errors():
    result = validate_password('weak')
    assert result[0] == 'error'
    errors = result[1]['password']
    assert 'should be between 12 and 72 character(s)' in errors
    assert 'at least one upper case character' in errors
    assert 'at least one digit or punctuation character' in errors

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

class TestValidatePasswordCharacterRequirements:
    @pytest.mark.parametrize('password', [
        'StrongP@ssw0rd!',
        'P@ssw0rd!Strong',
        '!StrongP@ssw0rd'
    ])
    def test_validate_password_valid_character_requirements(self, password):
        result = validate_password(password)
        assert result[0] == 'ok'

    @pytest.mark.parametrize('password, missing_requirement', [
        ('strongp@ssw0rd!', 'at least one upper case character'),
        ('STRONGP@SSW0RD!', 'at least one lower case character'),
        ('StrongPassword', 'at least one digit or punctuation character')
    ])
    def test_validate_password_missing_character_requirements(self, password, missing_requirement):
        result = validate_password(password)
        assert result[0] == 'error'
        assert missing_requirement in result[1]['password']