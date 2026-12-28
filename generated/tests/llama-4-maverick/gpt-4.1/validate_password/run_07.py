# test_implementation.py
from implementation import validate_password
import pytest

class TestValidatePassword:
    def test_none_password(self):
        result = validate_password(None)
        assert result == ('error', {'password': ["can't be blank"]})

    def test_empty_password(self):
        result = validate_password('')
        assert result == ('error', {'password': ["can't be blank"]})

    def test_non_string_password(self):
        result = validate_password(12345)
        assert result == ('error', {'password': ["can't be blank"]})

    def test_password_too_short(self):
        result = validate_password('Short1!')
        assert result[0] == 'error'
        assert 'should be at least 12 character(s)' in result[1]['password']

    def test_password_too_long(self):
        long_password = 'a' * 73
        result = validate_password(long_password)
        assert result[0] == 'error'
        assert 'should be at most 72 character(s)' in result[1]['password']

    def test_password_missing_lowercase(self):
        result = validate_password('ALLCAPS1!')
        assert result[0] == 'error'
        assert 'at least one lower case character' in result[1]['password']

    def test_password_missing_uppercase(self):
        result = validate_password('alllower1!')
        assert result[0] == 'error'
        assert 'at least one upper case character' in result[1]['password']

    def test_password_missing_digit_or_punctuation(self):
        result = validate_password('NoDigitOrPunct')
        assert result[0] == 'error'
        assert 'at least one digit or punctuation character' in result[1]['password']

    def test_valid_password(self):
        password = 'StrongP@ssw0rd!'
        result = validate_password(password)
        assert result == ('ok', {'password': password})

    def test_multiple_errors(self):
        password = 'weak'
        result = validate_password(password)
        assert result[0] == 'error'
        errors = result[1]['password']
        assert 'should be at least 12 character(s)' in errors
        assert 'at least one upper case character' in errors
        assert 'at least one digit or punctuation character' in errors

    @pytest.mark.parametrize("password", [
        'ValidP@ssw0rd!',
        'AnotherV@l1dP@ss!',
        'P@ssw0rdIsStrong123'
    ])
    def test_various_valid_passwords(self, password):
        result = validate_password(password)
        assert result == ('ok', {'password': password})

    @pytest.mark.parametrize("password, expected_errors", [
        ('short', ['should be at least 12 character(s)', 'at least one digit or punctuation character']),
        ('long' * 10, ['should be at most 72 character(s)']),
        ('ALLCAPS', ['at least one lower case character', 'at least one digit or punctuation character']),
        ('alllower', ['at least one upper case character', 'at least one digit or punctuation character']),
    ])
    def test_edge_cases(self, password, expected_errors):
        result = validate_password(password)
        assert result[0] == 'error'
        assert all(error in result[1]['password'] for error in expected_errors)