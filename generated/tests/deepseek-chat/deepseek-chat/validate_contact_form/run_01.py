import pytest
from implementation import validate_contact_form

@pytest.fixture
def valid_input():
    return {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }

def test_valid_input(valid_input):
    status, data = validate_contact_form(valid_input)
    assert status == "ok"
    assert data == valid_input

def test_missing_field(valid_input):
    invalid_input = valid_input.copy()
    del invalid_input["first_name"]
    status, errors = validate_contact_form(invalid_input)
    assert status == "error"
    assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

def test_empty_field(valid_input):
    invalid_input = valid_input.copy()
    invalid_input["first_name"] = "   "
    status, errors = validate_contact_form(invalid_input)
    assert status == "error"
    assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

def test_invalid_email_format(valid_input):
    invalid_input = valid_input.copy()
    invalid_input["email"] = "invalid-email"
    status, errors = validate_contact_form(invalid_input)
    assert status == "error"
    assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

def test_invalid_privacy_value(valid_input):
    invalid_input = valid_input.copy()
    invalid_input["privacy"] = "false"
    status, errors = validate_contact_form(invalid_input)
    assert status == "error"
    assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

def test_multiple_errors(valid_input):
    invalid_input = {
        "first_name": "",
        "last_name": "",
        "email": "notanemail",
        "subject": "",
        "message": "",
        "privacy": "false"
    }
    status, errors = validate_contact_form(invalid_input)
    assert status == "error"
    assert len(errors) == 6
    assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
    assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

def test_non_required_fields_ignored(valid_input):
    invalid_input = valid_input.copy()
    invalid_input["extra_field"] = "extra"
    status, data = validate_contact_form(invalid_input)
    assert status == "ok"
    assert data == valid_input