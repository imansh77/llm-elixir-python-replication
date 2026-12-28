# test_implementation.py
import pytest
from implementation import validate_contact_form

@pytest.fixture
def valid_form_data():
    return {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }

def test_validate_contact_form_valid_data(valid_form_data):
    status, result = validate_contact_form(valid_form_data)
    assert status == "ok"
    assert result == valid_form_data

def test_validate_contact_form_missing_fields():
    form_data = {}
    status, error_map = validate_contact_form(form_data)
    assert status == "error"
    expected_errors = {
        'first_name': 'Bitte gib deinen Vornamen ein',
        'last_name': 'Bitte gib deinen Nachnamen ein',
        'email': 'Bitte gib eine gültige E-Mail-Adresse ein',
        'subject': 'Bitte gib einen Betreff ein',
        'message': 'Bitte gib eine Nachricht ein',
        'privacy': 'Bitte bestätige die Datenschutzrichtlinie'
    }
    assert error_map == expected_errors

def test_validate_contact_form_blank_fields():
    form_data = {
        "first_name": "   ",
        "last_name": "",
        "email": "   ",
        "subject": "",
        "message": "   ",
        "privacy": "   "
    }
    status, error_map = validate_contact_form(form_data)
    assert status == "error"
    expected_errors = {
        'first_name': 'Bitte gib deinen Vornamen ein',
        'last_name': 'Bitte gib deinen Nachnamen ein',
        'email': 'Bitte gib eine gültige E-Mail-Adresse ein',
        'subject': 'Bitte gib einen Betreff ein',
        'message': 'Bitte gib eine Nachricht ein',
        'privacy': 'Bitte bestätige die Datenschutzrichtlinie'
    }
    assert error_map == expected_errors

def test_validate_contact_form_invalid_email():
    form_data = valid_form_data().copy()
    form_data['email'] = 'notanemail'
    status, error_map = validate_contact_form(form_data)
    assert status == "error"
    assert 'email' in error_map
    assert error_map['email'] == 'Bitte gib eine gültige E-Mail-Adresse ein'

def test_validate_contact_form_invalid_privacy():
    form_data = valid_form_data().copy()
    form_data['privacy'] = 'false'
    status, error_map = validate_contact_form(form_data)
    assert status == "error"
    assert 'privacy' in error_map
    assert error_map['privacy'] == 'Bitte bestätige die Datenschutzrichtlinie'

def test_validate_contact_form_multiple_errors():
    form_data = {
        "first_name": "",
        "last_name": "",
        "email": "notanemail",
        "subject": "",
        "message": "",
        "privacy": "false"
    }
    status, error_map = validate_contact_form(form_data)
    assert status == "error"
    expected_errors = {
        'first_name': 'Bitte gib deinen Vornamen ein',
        'last_name': 'Bitte gib deinen Nachnamen ein',
        'email': 'Bitte gib eine gültige E-Mail-Adresse ein',
        'subject': 'Bitte gib einen Betreff ein',
        'message': 'Bitte gib eine Nachricht ein',
        'privacy': 'Bitte bestätige die Datenschutzrichtlinie'
    }
    assert error_map == expected_errors

def test_validate_contact_form_unknown_fields_ignored():
    form_data = valid_form_data().copy()
    form_data['unknown_field'] = 'some_value'
    status, result = validate_contact_form(form_data)
    assert status == "ok"
    assert 'unknown_field' not in result

def test_validate_contact_form_empty_email_not_validated_against_regex():
    form_data = valid_form_data().copy()
    form_data['email'] = ''
    status, error_map = validate_contact_form(form_data)
    assert status == "error"
    assert 'email' in error_map
    assert error_map['email'] == 'Bitte gib eine gültige E-Mail-Adresse ein'

def test_validate_contact_form_privacy_case_sensitive():
    form_data = valid_form_data().copy()
    form_data['privacy'] = 'True'
    status, error_map = validate_contact_form(form_data)
    assert status == "error"
    assert 'privacy' in error_map
    assert error_map['privacy'] == 'Bitte bestätige die Datenschutzrichtlinie'