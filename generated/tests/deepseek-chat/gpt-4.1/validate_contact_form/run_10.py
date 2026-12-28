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
    result = validate_contact_form(valid_form_data)
    assert result == ("ok", valid_form_data)

def test_missing_fields():
    form_data = {"first_name": "", "privacy": "true"}
    result = validate_contact_form(form_data)
    assert result == ("error", {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib eine gültige E-Mail-Adresse ein",
        "subject": "Bitte gib einen Betreff ein",
        "message": "Bitte gib eine Nachricht ein"
    })

def test_invalid_email():
    form_data = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "notanemail",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "true"
    }
    result = validate_contact_form(form_data)
    assert result == ("error", {"email": "Bitte gib eine gültige E-Mail-Adresse ein"})

def test_invalid_privacy():
    form_data = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "false"
    }
    result = validate_contact_form(form_data)
    assert result == ("error", {"privacy": "Bitte bestätige die Datenschutzrichtlinie"})

def test_multiple_errors():
    form_data = {
        "first_name": "",
        "last_name": "",
        "email": "notanemail",
        "subject": "",
        "message": "",
        "privacy": "false"
    }
    result = validate_contact_form(form_data)
    assert result == ("error", {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib eine gültige E-Mail-Adresse ein",
        "subject": "Bitte gib einen Betreff ein",
        "message": "Bitte gib eine Nachricht ein",
        "privacy": "Bitte bestätige die Datenschutzrichtlinie"
    })

def test_empty_form_data():
    form_data = {}
    result = validate_contact_form(form_data)
    assert result == ("error", {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib eine gültige E-Mail-Adresse ein",
        "subject": "Bitte gib einen Betreff ein",
        "message": "Bitte gib eine Nachricht ein",
        "privacy": "Bitte bestätige die Datenschutzrichtlinie"
    })

def test_whitespace_fields():
    form_data = {
        "first_name": " ",
        "last_name": " ",
        "email": " ",
        "subject": " ",
        "message": " ",
        "privacy": "true"
    }
    result = validate_contact_form(form_data)
    assert result == ("error", {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib eine gültige E-Mail-Adresse ein",
        "subject": "Bitte gib einen Betreff ein",
        "message": "Bitte gib eine Nachricht ein"
    })

def test_extra_fields_ignored(valid_form_data):
    form_data = valid_form_data.copy()
    form_data["extra_field"] = "extra_value"
    result = validate_contact_form(form_data)
    assert result == ("ok", valid_form_data)