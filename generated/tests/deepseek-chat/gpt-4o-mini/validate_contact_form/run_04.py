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

def test_valid_form(valid_form_data):
    status, data = validate_contact_form(valid_form_data)
    assert status == "ok"
    assert data == valid_form_data

def test_missing_all_fields():
    status, errors = validate_contact_form({})
    assert status == "error"
    assert len(errors) == 6
    assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
    assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
    assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
    assert errors["subject"] == "Bitte gib einen Betreff ein"
    assert errors["message"] == "Bitte gib eine Nachricht ein"
    assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

def test_empty_fields():
    status, errors = validate_contact_form({
        "first_name": "",
        "last_name": " ",
        "email": "",
        "subject": " ",
        "message": "",
        "privacy": ""
    })
    assert status == "error"
    assert len(errors) == 6
    assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
    assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
    assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
    assert errors["subject"] == "Bitte gib einen Betreff ein"
    assert errors["message"] == "Bitte gib eine Nachricht ein"
    assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

def test_invalid_email():
    status, errors = validate_contact_form({
        "first_name": "John",
        "last_name": "Doe",
        "email": "notanemail",
        "subject": "Test",
        "message": "Test",
        "privacy": "true"
    })
    assert status == "error"
    assert len(errors) == 1
    assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

def test_invalid_privacy_values():
    for invalid_value in ["false", "True", "TRUE", "1", "yes"]:
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Test",
            "message": "Test",
            "privacy": invalid_value
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert len(errors) == 1
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

def test_multiple_errors():
    status, errors = validate_contact_form({
        "first_name": "",
        "last_name": "",
        "email": "invalid_email",
        "subject": "",
        "message": "",
        "privacy": "false"
    })
    assert status == "error"
    assert len(errors) == 6
    assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
    assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
    assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
    assert errors["subject"] == "Bitte gib einen Betreff ein"
    assert errors["message"] == "Bitte gib eine Nachricht ein"
    assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

def test_ignores_unknown_fields(valid_form_data):
    form_data = valid_form_data.copy()
    form_data["unknown_field"] = "some value"
    status, data = validate_contact_form(form_data)
    assert status == "ok"
    assert data == valid_form_data