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
    input_data = {
        "first_name": "Anna",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "privacy": "true"
    }
    status, result = validate_contact_form(input_data)
    assert status == "error"
    assert "last_name" in result
    assert "message" in result

def test_validate_contact_form_empty_fields():
    input_data = {
        "first_name": "",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    status, result = validate_contact_form(input_data)
    assert status == "error"
    assert "first_name" in result

def test_validate_contact_form_whitespace_fields():
    input_data = {
        "first_name": "   ",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    status, result = validate_contact_form(input_data)
    assert status == "error"
    assert "first_name" in result

def test_validate_contact_form_invalid_email():
    input_data = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "notanemail",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    status, result = validate_contact_form(input_data)
    assert status == "error"
    assert "email" in result

def test_validate_contact_form_empty_email():
    input_data = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    status, result = validate_contact_form(input_data)
    assert status == "error"
    assert "email" in result

def test_validate_contact_form_invalid_privacy():
    input_data = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "false"
    }
    status, result = validate_contact_form(input_data)
    assert status == "error"
    assert "privacy" in result

def test_validate_contact_form_multiple_errors():
    input_data = {
        "first_name": "",
        "last_name": "",
        "email": "notanemail",
        "subject": "",
        "message": "",
        "privacy": "false"
    }
    status, result = validate_contact_form(input_data)
    assert status == "error"
    assert len(result) == 6
    assert "first_name" in result
    assert "last_name" in result
    assert "email" in result
    assert "subject" in result
    assert "message" in result
    assert "privacy" in result

def test_validate_contact_form_unknown_fields_ignored():
    input_data = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true",
        "unknown_field": "value"
    }
    status, result = validate_contact_form(input_data)
    assert status == "ok"
    assert result == input_data

def test_validate_contact_form_empty_input():
    input_data = {}
    status, result = validate_contact_form(input_data)
    assert status == "error"
    assert len(result) == 6
    assert "first_name" in result
    assert "last_name" in result
    assert "email" in result
    assert "subject" in result
    assert "message" in result
    assert "privacy" in result