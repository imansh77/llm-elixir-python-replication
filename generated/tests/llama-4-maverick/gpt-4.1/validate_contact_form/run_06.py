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
    result, data = validate_contact_form(valid_input)
    assert result == "ok"
    assert data == valid_input

def test_validate_contact_form_missing_fields():
    form_data = {}
    result, error_map = validate_contact_form(form_data)
    assert result == "error"
    expected_errors = {
        'first_name': 'Bitte gib deinen Vornamen ein',
        'last_name': 'Bitte gib deinen Nachnamen ein',
        'email': 'Bitte gib eine gültige E-Mail-Adresse ein',
        'subject': 'Bitte gib einen Betreff ein',
        'message': 'Bitte gib eine Nachricht ein',
        'privacy': 'Bitte bestätige die Datenschutzrichtlinie'
    }
    assert error_map == expected_errors

def test_validate_contact_form_empty_fields():
    form_data = {
        "first_name": "",
        "last_name": " ",
        "email": "\t",
        "subject": "",
        "message": "   ",
        "privacy": "true"
    }
    result, error_map = validate_contact_form(form_data)
    assert result == "error"
    expected_errors = {
        'first_name': 'Bitte gib deinen Vornamen ein',
        'last_name': 'Bitte gib deinen Nachnamen ein',
        'email': 'Bitte gib eine gültige E-Mail-Adresse ein',
        'subject': 'Bitte gib einen Betreff ein',
        'message': 'Bitte gib eine Nachricht ein',
    }
    assert error_map == expected_errors

def test_validate_contact_form_invalid_email():
    form_data = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "notanemail",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "true"
    }
    result, error_map = validate_contact_form(form_data)
    assert result == "error"
    assert error_map == {'email': 'Bitte gib eine gültige E-Mail-Adresse ein'}

def test_validate_contact_form_invalid_privacy():
    form_data = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "false"
    }
    result, error_map = validate_contact_form(form_data)
    assert result == "error"
    assert error_map == {'privacy': 'Bitte bestätige die Datenschutzrichtlinie'}

def test_validate_contact_form_multiple_errors():
    form_data = {
        "first_name": "",
        "last_name": "",
        "email": "notanemail",
        "subject": "",
        "message": "",
        "privacy": "false"
    }
    result, error_map = validate_contact_form(form_data)
    assert result == "error"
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
    form_data = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true",
        "unknown_field": "some value"
    }
    result, data = validate_contact_form(form_data)
    assert result == "ok"
    assert data == form_data

def test_validate_contact_form_case_sensitive_privacy():
    form_data = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "True"
    }
    result, error_map = validate_contact_form(form_data)
    assert result == "error"
    assert error_map == {'privacy': 'Bitte bestätige die Datenschutzrichtlinie'}

def test_validate_contact_form_valid_email_formats():
    valid_emails = ["test@example.com", "test.test@example.co.uk", "test123@example.io"]
    for email in valid_emails:
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": email,
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        result, data = validate_contact_form(form_data)
        assert result == "ok"
        assert data == form_data

def test_validate_contact_form_invalid_email_formats():
    invalid_emails = ["@example.com", "test@", "test.example.com", "test@.com"]
    for email in invalid_emails:
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": email,
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        result, error_map = validate_contact_form(form_data)
        assert result == "error"
        assert error_map == {'email': 'Bitte gib eine gültige E-Mail-Adresse ein'}