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

def test_valid_form_data(valid_form_data):
    result, data = validate_contact_form(valid_form_data)
    assert result == "ok"
    assert data == valid_form_data

def test_missing_fields():
    result, errors = validate_contact_form({})
    assert result == "error"
    assert errors == {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib eine gültige E-Mail-Adresse ein",
        "subject": "Bitte gib einen Betreff ein",
        "message": "Bitte gib eine Nachricht ein",
        "privacy": "Bitte bestätige die Datenschutzrichtlinie"
    }

def test_blank_fields():
    form_data = {
        "first_name": "  ",
        "last_name": "  ",
        "email": "  ",
        "subject": "  ",
        "message": "  ",
        "privacy": "  "
    }
    result, errors = validate_contact_form(form_data)
    assert result == "error"
    assert errors == {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib eine gültige E-Mail-Adresse ein",
        "subject": "Bitte gib einen Betreff ein",
        "message": "Bitte gib eine Nachricht ein",
        "privacy": "Bitte bestätige die Datenschutzrichtlinie"
    }

def test_invalid_email():
    form_data = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "notanemail",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "true"
    }
    result, errors = validate_contact_form(form_data)
    assert result == "error"
    assert errors == {
        "email": "Bitte gib eine gültige E-Mail-Adresse ein"
    }

def test_invalid_privacy():
    form_data = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "false"
    }
    result, errors = validate_contact_form(form_data)
    assert result == "error"
    assert errors == {
        "privacy": "Bitte bestätige die Datenschutzrichtlinie"
    }

def test_multiple_errors():
    form_data = {
        "first_name": "",
        "last_name": "Doe",
        "email": "invalidemail",
        "subject": "Frage",
        "message": "",
        "privacy": "false"
    }
    result, errors = validate_contact_form(form_data)
    assert result == "error"
    assert errors == {
        "first_name": "Bitte gib deinen Vornamen ein",
        "email": "Bitte gib eine gültige E-Mail-Adresse ein",
        "message": "Bitte gib eine Nachricht ein",
        "privacy": "Bitte bestätige die Datenschutzrichtlinie"
    }

def test_extra_fields_ignored(valid_form_data):
    form_data = valid_form_data.copy()
    form_data["extra_field"] = "value"
    result, data = validate_contact_form(form_data)
    assert result == "ok"
    assert "extra_field" not in data