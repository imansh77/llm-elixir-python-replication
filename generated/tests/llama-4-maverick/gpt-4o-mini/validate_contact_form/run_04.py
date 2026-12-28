# test_implementation.py
import pytest
from implementation import validate_contact_form

@pytest.fixture
def valid_form_data():
    return {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }

def test_validate_contact_form_valid_data(valid_form_data):
    status, result = validate_contact_form(valid_form_data)
    assert status == "ok"
    assert result == valid_form_data

def test_validate_contact_form_missing_required_fields():
    form_data = {}
    status, error_map = validate_contact_form(form_data)
    assert status == "error"
    assert set(error_map.keys()) == {"first_name", "last_name", "email", "subject", "message", "privacy"}

def test_validate_contact_form_blank_required_fields():
    form_data = {field: " " for field in ["first_name", "last_name", "email", "subject", "message", "privacy"]}
    status, error_map = validate_contact_form(form_data)
    assert status == "error"
    assert set(error_map.keys()) == {"first_name", "last_name", "email", "subject", "message", "privacy"}

def test_validate_contact_form_invalid_email(valid_form_data):
    form_data = valid_form_data.copy()
    form_data["email"] = "notanemail"
    status, error_map = validate_contact_form(form_data)
    assert status == "error"
    assert "email" in error_map

def test_validate_contact_form_invalid_privacy(valid_form_data):
    form_data = valid_form_data.copy()
    form_data["privacy"] = "false"
    status, error_map = validate_contact_form(form_data)
    assert status == "error"
    assert "privacy" in error_map

def test_validate_contact_form_multiple_errors(valid_form_data):
    form_data = valid_form_data.copy()
    form_data["email"] = "notanemail"
    form_data["privacy"] = "false"
    form_data["first_name"] = ""
    status, error_map = validate_contact_form(form_data)
    assert status == "error"
    assert len(error_map) > 1

def test_validate_contact_form_unknown_fields_ignored(valid_form_data):
    form_data = valid_form_data.copy()
    form_data["unknown_field"] = "some_value"
    status, result = validate_contact_form(form_data)
    assert status == "ok"
    assert "unknown_field" not in result

def test_validate_contact_form_empty_email(valid_form_data):
    form_data = valid_form_data.copy()
    form_data["email"] = ""
    status, error_map = validate_contact_form(form_data)
    assert status == "error"
    assert "email" in error_map
    assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

def test_validate_contact_form_privacy_case_sensitive(valid_form_data):
    form_data = valid_form_data.copy()
    form_data["privacy"] = "True"
    status, error_map = validate_contact_form(form_data)
    assert status == "error"
    assert "privacy" in error_map

def test_validate_contact_form_valid_email_format(valid_form_data):
    valid_emails = ["test@example.com", "test.test@example.co.uk", "test123@example.io"]
    for email in valid_emails:
        form_data = valid_form_data.copy()
        form_data["email"] = email
        status, result = validate_contact_form(form_data)
        assert status == "ok"