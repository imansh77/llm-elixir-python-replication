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
    assert len(error_map) == 6
    assert "first_name" in error_map
    assert "last_name" in error_map
    assert "email" in error_map
    assert "subject" in error_map
    assert "message" in error_map
    assert "privacy" in error_map

def test_validate_contact_form_empty_fields():
    form_data = {
        "first_name": "",
        "last_name": "",
        "email": "",
        "subject": "",
        "message": "",
        "privacy": ""
    }
    result, error_map = validate_contact_form(form_data)
    assert result == "error"
    assert len(error_map) == 6
    assert "first_name" in error_map
    assert "last_name" in error_map
    assert "email" in error_map
    assert "subject" in error_map
    assert "message" in error_map
    assert "privacy" in error_map

def test_validate_contact_form_whitespace_fields():
    form_data = {
        "first_name": "   ",
        "last_name": "   ",
        "email": "   ",
        "subject": "   ",
        "message": "   ",
        "privacy": "   "
    }
    result, error_map = validate_contact_form(form_data)
    assert result == "error"
    assert len(error_map) == 6
    assert "first_name" in error_map
    assert "last_name" in error_map
    assert "email" in error_map
    assert "subject" in error_map
    assert "message" in error_map
    assert "privacy" in error_map

def test_validate_contact_form_invalid_email():
    form_data = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "notanemail",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    result, error_map = validate_contact_form(form_data)
    assert result == "error"
    assert len(error_map) == 1
    assert "email" in error_map

def test_validate_contact_form_invalid_privacy():
    form_data = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "false"
    }
    result, error_map = validate_contact_form(form_data)
    assert result == "error"
    assert len(error_map) == 1
    assert "privacy" in error_map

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
    assert len(error_map) == 6
    assert "first_name" in error_map
    assert "last_name" in error_map
    assert "email" in error_map
    assert "subject" in error_map
    assert "message" in error_map
    assert "privacy" in error_map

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

def test_validate_contact_form_privacy_case_sensitive():
    form_data = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "True"
    }
    result, error_map = validate_contact_form(form_data)
    assert result == "error"
    assert len(error_map) == 1
    assert "privacy" in error_map