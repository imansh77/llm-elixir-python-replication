# test_implementation.py
import pytest
from implementation import validate_contact_form

def test_validate_contact_form_valid_input():
    valid_input = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    result = validate_contact_form(valid_input)
    assert result[0] == 'ok'
    assert result[1] == valid_input

def test_validate_contact_form_missing_fields():
    missing_input = {
        "first_name": "Anna",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    result = validate_contact_form(missing_input)
    assert result[0] == 'error'
    assert 'last_name' in result[1]
    assert result[1]['last_name'] == 'Bitte gib deinen Nachnamen ein'

def test_validate_contact_form_blank_fields():
    blank_input = {
        "first_name": "",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    result = validate_contact_form(blank_input)
    assert result[0] == 'error'
    assert 'first_name' in result[1]
    assert result[1]['first_name'] == 'Bitte gib deinen Vornamen ein'

def test_validate_contact_form_invalid_email():
    invalid_email_input = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "notanemail",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    result = validate_contact_form(invalid_email_input)
    assert result[0] == 'error'
    assert 'email' in result[1]
    assert result[1]['email'] == 'Bitte gib eine gültige E-Mail-Adresse ein'

def test_validate_contact_form_invalid_privacy():
    invalid_privacy_input = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "false"
    }
    result = validate_contact_form(invalid_privacy_input)
    assert result[0] == 'error'
    assert 'privacy' in result[1]
    assert result[1]['privacy'] == 'Bitte bestätige die Datenschutzrichtlinie'

def test_validate_contact_form_multiple_errors():
    multiple_errors_input = {
        "first_name": "",
        "last_name": "",
        "email": "notanemail",
        "subject": "",
        "message": "",
        "privacy": "false"
    }
    result = validate_contact_form(multiple_errors_input)
    assert result[0] == 'error'
    assert len(result[1]) == 6
    assert 'first_name' in result[1]
    assert 'last_name' in result[1]
    assert 'email' in result[1]
    assert 'subject' in result[1]
    assert 'message' in result[1]
    assert 'privacy' in result[1]

def test_validate_contact_form_empty_email():
    empty_email_input = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    result = validate_contact_form(empty_email_input)
    assert result[0] == 'error'
    assert 'email' in result[1]
    assert result[1]['email'] == 'Bitte gib eine gültige E-Mail-Adresse ein'

def test_validate_contact_form_unknown_fields_ignored():
    unknown_fields_input = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true",
        "unknown_field": "value"
    }
    result = validate_contact_form(unknown_fields_input)
    assert result[0] == 'ok'
    assert result[1] == unknown_fields_input

def test_validate_contact_form_whitespace_fields():
    whitespace_fields_input = {
        "first_name": "   ",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    result = validate_contact_form(whitespace_fields_input)
    assert result[0] == 'error'
    assert 'first_name' in result[1]
    assert result[1]['first_name'] == 'Bitte gib deinen Vornamen ein'

def test_validate_contact_form_valid_email_format():
    valid_email_input = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    result = validate_contact_form(valid_email_input)
    assert result[0] == 'ok'

@pytest.mark.parametrize("email", ["test@example.com", "test.test@example.co.uk", "test123@example.io"])
def test_validate_contact_form_valid_email_formats(email):
    valid_email_input = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": email,
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    result = validate_contact_form(valid_email_input)
    assert result[0] == 'ok'

@pytest.mark.parametrize("email", ["notanemail", "test@.com", "test@example", "@example.com"])
def test_validate_contact_form_invalid_email_formats(email):
    invalid_email_input = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": email,
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    result = validate_contact_form(invalid_email_input)
    assert result[0] == 'error'
    assert 'email' in result[1]
    assert result[1]['email'] == 'Bitte gib eine gültige E-Mail-Adresse ein'