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
    assert set(error_map.keys()) == {'first_name', 'last_name', 'email', 'subject', 'message', 'privacy'}

def test_validate_contact_form_empty_fields():
    form_data = {
        "first_name": "",
        "last_name": " ",
        "email": "\t",
        "subject": "",
        "message": "   ",
        "privacy": ""
    }
    result, error_map = validate_contact_form(form_data)
    assert result == "error"
    assert set(error_map.keys()) == {'first_name', 'last_name', 'email', 'subject', 'message', 'privacy'}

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
    assert 'email' in error_map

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
    assert 'privacy' in error_map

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
    assert set(error_map.keys()) == {'first_name', 'last_name', 'email', 'subject', 'message', 'privacy'}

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
    result, data = validate_contact_form(form_data)
    assert result == "ok"
    assert data == form_data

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

def test_validate_contact_form_invalid_email_formats():
    invalid_emails = ["notanemail", "test@.com", "test@example", "@example.com"]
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
        assert 'email' in error_map

def test_validate_contact_form_privacy_case_sensitivity():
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
    assert 'privacy' in error_map