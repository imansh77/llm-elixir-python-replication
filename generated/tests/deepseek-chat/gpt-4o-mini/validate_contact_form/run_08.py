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
    status, data = validate_contact_form(valid_form_data)
    assert status == "ok"
    assert data == valid_form_data

def test_missing_fields():
    form_data = {"privacy": "true"}
    status, errors = validate_contact_form(form_data)
    assert status == "error"
    assert errors == {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib eine gültige E-Mail-Adresse ein",
        "subject": "Bitte gib einen Betreff ein",
        "message": "Bitte gib eine Nachricht ein"
    }

def test_blank_fields():
    form_data = {
        "first_name": "  ",
        "last_name": "  ",
        "email": "  ",
        "subject": "  ",
        "message": "  ",
        "privacy": "true"
    }
    status, errors = validate_contact_form(form_data)
    assert status == "error"
    assert errors == {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib eine gültige E-Mail-Adresse ein",
        "subject": "Bitte gib einen Betreff ein",
        "message": "Bitte gib eine Nachricht ein"
    }

def test_invalid_email():
    form_data = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "notanemail",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    status, errors = validate_contact_form(form_data)
    assert status == "error"
    assert errors == {
        "email": "Bitte gib eine gültige E-Mail-Adresse ein"
    }

def test_invalid_privacy():
    form_data = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "false"
    }
    status, errors = validate_contact_form(form_data)
    assert status == "error"
    assert errors == {
        "privacy": "Bitte bestätige die Datenschutzrichtlinie"
    }

def test_multiple_errors():
    form_data = {
        "first_name": "",
        "last_name": "",
        "email": "notanemail",
        "subject": "",
        "message": "",
        "privacy": "false"
    }
    status, errors = validate_contact_form(form_data)
    assert status == "error"
    assert errors == {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib eine gültige E-Mail-Adresse ein",
        "subject": "Bitte gib einen Betreff ein",
        "message": "Bitte gib eine Nachricht ein",
        "privacy": "Bitte bestätige die Datenschutzrichtlinie"
    }

def test_unknown_fields_ignored(valid_form_data):
    form_data = valid_form_data.copy()
    form_data["unknown_field"] = "some value"
    status, data = validate_contact_form(form_data)
    assert status == "ok"
    assert data == valid_form_data