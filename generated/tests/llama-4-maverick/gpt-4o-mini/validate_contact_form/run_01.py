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
    status, result = validate_contact_form(valid_input)
    assert status == "ok"
    assert result == valid_input

def test_validate_contact_form_missing_fields():
    input_data = {}
    status, error_map = validate_contact_form(input_data)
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
    input_data = {
        "first_name": "   ",
        "last_name": "",
        "email": "   ",
        "subject": "\t",
        "message": "\n",
        "privacy": "   "
    }
    status, error_map = validate_contact_form(input_data)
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
    input_data = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "notanemail",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "true"
    }
    status, error_map = validate_contact_form(input_data)
    assert status == "error"
    assert 'email' in error_map
    assert error_map['email'] == 'Bitte gib eine gültige E-Mail-Adresse ein'

def test_validate_contact_form_invalid_privacy():
    input_data = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "false"
    }
    status, error_map = validate_contact_form(input_data)
    assert status == "error"
    assert 'privacy' in error_map
    assert error_map['privacy'] == 'Bitte bestätige die Datenschutzrichtlinie'

def test_validate_contact_form_multiple_errors():
    input_data = {
        "first_name": "",
        "last_name": "",
        "email": "notanemail",
        "subject": "",
        "message": "",
        "privacy": "false"
    }
    status, error_map = validate_contact_form(input_data)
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
    input_data = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true",
        "unknown_field": "some value"
    }
    status, result = validate_contact_form(input_data)
    assert status == "ok"
    assert result == input_data

def test_validate_contact_form_valid_email_formats():
    valid_emails = ["test@example.com", "test.test@example.co.uk", "test123@example.io"]
    for email in valid_emails:
        input_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": email,
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, result = validate_contact_form(input_data)
        assert status == "ok"
        assert result == input_data

def test_validate_contact_form_invalid_email_formats():
    invalid_emails = ["notanemail", "test@.com", "test@example", "@example.com"]
    for email in invalid_emails:
        input_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": email,
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, error_map = validate_contact_form(input_data)
        assert status == "error"
        assert 'email' in error_map
        assert error_map['email'] == 'Bitte gib eine gültige E-Mail-Adresse ein'