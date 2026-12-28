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
    assert result[0] == "ok"
    assert result[1] == valid_input

def test_validate_contact_form_missing_fields():
    form_data = {}
    result = validate_contact_form(form_data)
    assert result[0] == "error"
    expected_errors = {
        'first_name': 'Bitte gib deinen Vornamen ein',
        'last_name': 'Bitte gib deinen Nachnamen ein',
        'email': 'Bitte gib eine gültige E-Mail-Adresse ein',
        'subject': 'Bitte gib einen Betreff ein',
        'message': 'Bitte gib eine Nachricht ein',
        'privacy': 'Bitte bestätige die Datenschutzrichtlinie'
    }
    assert result[1] == expected_errors

def test_validate_contact_form_blank_fields():
    form_data = {
        "first_name": "   ",
        "last_name": "",
        "email": "   ",
        "subject": "",
        "message": "   ",
        "privacy": "true"
    }
    result = validate_contact_form(form_data)
    assert result[0] == "error"
    expected_errors = {
        'first_name': 'Bitte gib deinen Vornamen ein',
        'last_name': 'Bitte gib deinen Nachnamen ein',
        'email': 'Bitte gib eine gültige E-Mail-Adresse ein',
        'subject': 'Bitte gib einen Betreff ein',
        'message': 'Bitte gib eine Nachricht ein',
    }
    assert result[1] == expected_errors

def test_validate_contact_form_invalid_email():
    form_data = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "notanemail",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    result = validate_contact_form(form_data)
    assert result[0] == "error"
    assert result[1] == {'email': 'Bitte gib eine gültige E-Mail-Adresse ein'}

def test_validate_contact_form_invalid_privacy():
    form_data = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "false"
    }
    result = validate_contact_form(form_data)
    assert result[0] == "error"
    assert result[1] == {'privacy': 'Bitte bestätige die Datenschutzrichtlinie'}

def test_validate_contact_form_multiple_errors():
    form_data = {
        "first_name": "",
        "last_name": "   ",
        "email": "notanemail",
        "subject": "",
        "message": "",
        "privacy": "false"
    }
    result = validate_contact_form(form_data)
    assert result[0] == "error"
    expected_errors = {
        'first_name': 'Bitte gib deinen Vornamen ein',
        'last_name': 'Bitte gib deinen Nachnamen ein',
        'email': 'Bitte gib eine gültige E-Mail-Adresse ein',
        'subject': 'Bitte gib einen Betreff ein',
        'message': 'Bitte gib eine Nachricht ein',
        'privacy': 'Bitte bestätige die Datenschutzrichtlinie'
    }
    assert result[1] == expected_errors

def test_validate_contact_form_unknown_fields_ignored():
    form_data = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true",
        "unknown_field": "value"
    }
    result = validate_contact_form(form_data)
    assert result[0] == "ok"
    assert result[1] == form_data

def test_validate_contact_form_valid_email_format():
    valid_emails = ["test@example.com", "test.test@example.co.uk", "test123@example.io"]
    for email in valid_emails:
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": email,
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        result = validate_contact_form(form_data)
        assert result[0] == "ok"

def test_validate_contact_form_invalid_email_format():
    invalid_emails = ["@example.com", "test@", "test.example.com", "test@.com"]
    for email in invalid_emails:
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": email,
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        assert result[1] == {'email': 'Bitte gib eine gültige E-Mail-Adresse ein'}