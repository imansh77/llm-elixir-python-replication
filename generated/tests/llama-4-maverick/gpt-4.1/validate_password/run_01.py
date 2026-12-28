# test_implementation.py
import pytest
from implementation import validate_password

def test_validate_password_none():
    result = validate_password(None)
    assert result == ('error', {'password': ["can't be blank"]})

def test_validate_password_empty_string():
    result = validate_password('')
    assert result == ('error', {'password': ["can't be blank"]})

def test_validate_password_non_string():
    result = validate_password(123)
    assert result == ('error', {'password': ["can't be blank"]})

def test_validate_password_too_short():
    result = validate_password('Short1!')
    assert result == ('error', {'password': ['should be at least 12 character(s)']})

def test_validate_password_too_long():
    password = 'a' * 73
    result = validate_password(password)
    assert result == ('error', {'password': ['should be at most 72 character(s)']})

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
        'should be at least 12 character(s)',
        'at least one upper case character',
        'at least one digit or punctuation character'
    ]
    assert result == ('error', {'password': expected_errors})

def test_validate_password_valid():
    password = 'StrongP@ssw0rd!'
    result = validate_password(password)
    assert result == ('ok', {'password': password})

def test_validate_password_valid_long():
    password = 'a' * 72
    password = password[:11] + 'P@ssw0rd!' + password[11 + 8:]
    result = validate_password(password)
    assert result == ('ok', {'password': password})

class TestValidatePasswordEdgeCases:
    @pytest.mark.parametrize("password", ['a' * 12, 'a' * 72])
    def test_validate_password_length_edge_cases(self, password):
        password = password[:11] + 'P@ssw0rd!' + password[11 + 8:]
        result = validate_password(password)
        assert result[0] == 'ok'

    @pytest.mark.parametrize("password", ['P@ssw0rd!lower', 'lowerP@ssw0rd!'])
    def test_validate_password_lowercase(self, password):
        result = validate_password(password)
        assert result[0] == 'ok'

    @pytest.mark.parametrize("password", ['p@ssw0rd!UPPER', 'lowerP@SSW0RD!'])
    def test_validate_password_uppercase(self, password):
        result = validate_password(password)
        assert result[0] == 'ok'

    @pytest.mark.parametrize("password", ['lowerUPPER!0', 'lowerUPPER0!', 'lowerUPPER!@'])
    def test_validate_password_digit_or_punctuation(self, password):
        result = validate_password(password)
        assert result[0] == 'ok'