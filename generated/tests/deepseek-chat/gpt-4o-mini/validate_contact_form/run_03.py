import pytest
from implementation import validate_contact_form

# Test data constants
VALID_FORM_DATA = {
    "first_name": "Anna",
    "last_name": "Muster",
    "email": "anna@example.com",
    "subject": "Kontakt",
    "message": "Ich habe eine Frage.",
    "privacy": "true"
}

@pytest.fixture
def valid_form_data():
    return VALID_FORM_DATA.copy()

def test_valid_form_data_returns_ok_and_input(valid_form_data):
    result, data = validate_contact_form(valid_form_data)
    assert result == "ok"
    assert data == valid_form_data

def test_missing_all_fields_returns_all_errors():
    result, errors = validate_contact_form({})
    assert result == "error"
    assert len(errors) == 6
    assert all(key in errors for key in ["first_name", "last_name", "email", "subject", "message", "privacy"])

def test_blank_fields_returns_errors():
    form_data = {
        "first_name": "   ",
        "last_name": "",
        "email": "",
        "subject": "",
        "message": "",
        "privacy": ""
    }
    result, errors = validate_contact_form(form_data)
    assert result == "error"
    assert len(errors) == 6

def test_invalid_email_format_returns_error():
    form_data = VALID_FORM_DATA.copy()
    form_data["email"] = "notanemail"
    result, errors = validate_contact_form(form_data)
    assert result == "error"
    assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

def test_invalid_privacy_value_returns_error():
    form_data = VALID_FORM_DATA.copy()
    form_data["privacy"] = "false"
    result, errors = validate_contact_form(form_data)
    assert result == "error"
    assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

def test_privacy_must_be_true_case_sensitive():
    form_data = VALID_FORM_DATA.copy()
    form_data["privacy"] = "True"
    result, errors = validate_contact_form(form_data)
    assert result == "error"
    assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

def test_valid_email_formats():
    valid_emails = [
        "user@example.com",
        "first.last@domain.co",
        "user+tag@example.org"
    ]
    for email in valid_emails:
        form_data = VALID_FORM_DATA.copy()
        form_data["email"] = email
        result, _ = validate_contact_form(form_data)
        assert result == "ok"

def test_multiple_errors_returned_together():
    form_data = {
        "first_name": "",
        "last_name": "",
        "email": "invalid",
        "subject": "   ",
        "message": "",
        "privacy": "no"
    }
    result, errors = validate_contact_form(form_data)
    assert result == "error"
    assert len(errors) == 6

def test_extra_fields_are_ignored():
    form_data = VALID_FORM_DATA.copy()
    form_data["extra_field"] = "should be ignored"
    result, data = validate_contact_form(form_data)
    assert result == "ok"
    assert "extra_field" not in data
    assert data == VALID_FORM_DATA

def test_partial_submission_returns_correct_errors():
    form_data = {
        "first_name": "John",
        "email": "john@example.com",
        "privacy": "true"
    }
    result, errors = validate_contact_form(form_data)
    assert result == "error"
    assert len(errors) == 3
    assert "first_name" not in errors
    assert "email" not in errors
    assert "privacy" not in errors
    assert all(key in errors for key in ["last_name", "subject", "message"])