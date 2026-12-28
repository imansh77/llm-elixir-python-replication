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

def test_validate_contact_form_missing_required_fields():
    form_data = {}
    result, errors = validate_contact_form(form_data)
    assert result == "error"
    assert set(errors.keys()) == set(["first_name", "last_name", "email", "subject", "message"])
    assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
    assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
    assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
    assert errors["subject"] == "Bitte gib einen Betreff ein"
    assert errors["message"] == "Bitte gib eine Nachricht ein"
    assert "privacy" in errors

def test_validate_contact_form_blank_required_fields():
    form_data = {
        "first_name": " ",
        "last_name": "",
        "email": "   ",
        "subject": "\t",
        "message": "\n",
        "privacy": "true"
    }
    result, errors = validate_contact_form(form_data)
    assert result == "error"
    assert set(errors.keys()) == set(["first_name", "last_name", "email", "subject", "message"])
    assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
    assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
    assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
    assert errors["subject"] == "Bitte gib einen Betreff ein"
    assert errors["message"] == "Bitte gib eine Nachricht ein"

def test_validate_contact_form_invalid_email():
    form_data = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "notanemail",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    result, errors = validate_contact_form(form_data)
    assert result == "error"
    assert "email" in errors
    assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

def test_validate_contact_form_invalid_privacy():
    form_data = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "false"
    }
    result, errors = validate_contact_form(form_data)
    assert result == "error"
    assert "privacy" in errors
    assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

def test_validate_contact_form_multiple_errors():
    form_data = {
        "first_name": "",
        "last_name": "",
        "email": "notanemail",
        "subject": "",
        "message": "",
        "privacy": "false"
    }
    result, errors = validate_contact_form(form_data)
    assert result == "error"
    assert set(errors.keys()) == set(["first_name", "last_name", "email", "subject", "message", "privacy"])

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

def test_validate_contact_form_non_string_values():
    form_data = {
        "first_name": 123,
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    result, errors = validate_contact_form(form_data)
    assert result == "error"
    assert "first_name" in errors

def test_validate_contact_form_valid_email_formats():
    valid_emails = ["anna@example.com", "anna.muster@example.co.uk", "anna+muster@example.com"]
    for email in valid_emails:
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": email,
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        result, data = validate_contact_form(form_data)
        assert result == "ok"
        assert data == form_data

def test_validate_contact_form_invalid_email_formats():
    invalid_emails = ["notanemail", "anna@example", "anna@.com", "@example.com"]
    for email in invalid_emails:
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": email,
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        result, errors = validate_contact_form(form_data)
        assert result == "error"
        assert "email" in errors
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"