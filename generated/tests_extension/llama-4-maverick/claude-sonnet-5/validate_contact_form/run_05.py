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
    form_data = {"privacy": "true"}
    result, error_map = validate_contact_form(form_data)
    assert result == "error"
    for field in ["first_name", "last_name", "email", "subject", "message"]:
        assert field in error_map
        assert error_map[field] in REQUIRED_FIELD_MESSAGES.values()

def test_validate_contact_form_blank_required_fields():
    form_data = {
        "first_name": " ",
        "last_name": "",
        "email": "   ",
        "subject": "\t",
        "message": "\n",
        "privacy": "true"
    }
    result, error_map = validate_contact_form(form_data)
    assert result == "error"
    for field in ["first_name", "last_name", "email", "subject", "message"]:
        assert field in error_map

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
    assert "email" in error_map
    assert error_map["email"] == EMAIL_INVALID_MESSAGE

def test_validate_contact_form_privacy_not_true():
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
    assert "privacy" in error_map
    assert error_map["privacy"] == PRIVACY_MESSAGE

def test_validate_contact_form_multiple_errors():
    form_data = {
        "first_name": "",
        "last_name": " ",
        "email": "notanemail",
        "subject": "",
        "message": "",
        "privacy": "false"
    }
    result, error_map = validate_contact_form(form_data)
    assert result == "error"
    assert len(error_map) == 6
    for field in ["first_name", "last_name", "email", "subject", "message", "privacy"]:
        assert field in error_map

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

def test_validate_contact_form_empty_dict():
    form_data = {}
    result, error_map = validate_contact_form(form_data)
    assert result == "error"
    for field in ["first_name", "last_name", "email", "subject", "message", "privacy"]:
        assert field in error_map

def test_validate_contact_form_non_string_values():
    form_data = {
        "first_name": 123,
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    result, error_map = validate_contact_form(form_data)
    assert result == "error"
    assert "first_name" in error_map

from implementation import REQUIRED_FIELD_MESSAGES, EMAIL_INVALID_MESSAGE, PRIVACY_MESSAGE