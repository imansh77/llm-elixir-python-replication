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
    input_data = {}
    result, error_map = validate_contact_form(input_data)
    assert result == "error"
    assert len(error_map) == 6
    assert "first_name" in error_map
    assert "last_name" in error_map
    assert "email" in error_map
    assert "subject" in error_map
    assert "message" in error_map
    assert "privacy" in error_map

def test_validate_contact_form_blank_fields():
    input_data = {
        "first_name": "   ",
        "last_name": "",
        "email": " ",
        "subject": "\t",
        "message": "\n",
        "privacy": ""
    }
    result, error_map = validate_contact_form(input_data)
    assert result == "error"
    assert len(error_map) == 6
    assert "first_name" in error_map
    assert "last_name" in error_map
    assert "email" in error_map
    assert "subject" in error_map
    assert "message" in error_map
    assert "privacy" in error_map

def test_validate_contact_form_invalid_email():
    input_data = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "notanemail",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "true"
    }
    result, error_map = validate_contact_form(input_data)
    assert result == "error"
    assert len(error_map) == 1
    assert "email" in error_map
    assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

def test_validate_contact_form_invalid_privacy():
    input_data = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "false"
    }
    result, error_map = validate_contact_form(input_data)
    assert result == "error"
    assert len(error_map) == 1
    assert "privacy" in error_map
    assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

def test_validate_contact_form_multiple_errors():
    input_data = {
        "first_name": "",
        "last_name": "Doe",
        "email": "notanemail",
        "subject": "",
        "message": "",
        "privacy": "false"
    }
    result, error_map = validate_contact_form(input_data)
    assert result == "error"
    assert len(error_map) == 5
    assert "first_name" in error_map
    assert "email" in error_map
    assert "subject" in error_map
    assert "message" in error_map
    assert "privacy" in error_map

def test_validate_contact_form_unknown_fields_ignored():
    input_data = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "true",
        "unknown_field": "value"
    }
    result, data = validate_contact_form(input_data)
    assert result == "ok"
    assert data == input_data

def test_validate_contact_form_valid_email_formats():
    valid_emails = ["user@example.com", "user.name@example.co.uk", "user123@example.io"]
    for email in valid_emails:
        input_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": email,
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        result, data = validate_contact_form(input_data)
        assert result == "ok"
        assert data == input_data

def test_validate_contact_form_invalid_email_formats():
    invalid_emails = ["@example.com", "user@", "user.example.com", "user@.com"]
    for email in invalid_emails:
        input_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": email,
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        result, error_map = validate_contact_form(input_data)
        assert result == "error"
        assert "email" in error_map
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"