import pytest
from implementation import validate_contact_form

def test_validate_contact_form_valid_input():
    form_data = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    result = validate_contact_form(form_data)
    assert result == ("ok", form_data)

def test_validate_contact_form_missing_fields():
    form_data = {"first_name": "", "privacy": "true"}
    result = validate_contact_form(form_data)
    assert result[0] == "error"
    assert result[1] == {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib deine E-Mail-Adresse ein",
        "subject": "Bitte gib einen Betreff ein",
        "message": "Bitte gib eine Nachricht ein"
    }

def test_validate_contact_form_invalid_email():
    form_data = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "notanemail",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "true"
    }
    result = validate_contact_form(form_data)
    assert result[0] == "error"
    assert result[1] == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

def test_validate_contact_form_invalid_privacy():
    form_data = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "false"
    }
    result = validate_contact_form(form_data)
    assert result[0] == "error"
    assert result[1] == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

def test_validate_contact_form_multiple_errors():
    form_data = {
        "first_name": "",
        "last_name": "",
        "email": "notanemail",
        "subject": "",
        "message": "",
        "privacy": "false"
    }
    result = validate_contact_form(form_data)
    assert result[0] == "error"
    assert result[1] == {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib eine gültige E-Mail-Adresse ein",
        "subject": "Bitte gib einen Betreff ein",
        "message": "Bitte gib eine Nachricht ein",
        "privacy": "Bitte bestätige die Datenschutzrichtlinie"
    }

def test_validate_contact_form_whitespace_fields():
    form_data = {
        "first_name": "   ",
        "last_name": "   ",
        "email": "   ",
        "subject": "   ",
        "message": "   ",
        "privacy": "true"
    }
    result = validate_contact_form(form_data)
    assert result[0] == "error"
    assert result[1] == {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib deine E-Mail-Adresse ein",
        "subject": "Bitte gib einen Betreff ein",
        "message": "Bitte gib eine Nachricht ein"
    }

def test_validate_contact_form_extra_fields():
    form_data = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "true",
        "extra_field": "extra_value"
    }
    result = validate_contact_form(form_data)
    assert result == ("ok", form_data)

def test_validate_contact_form_empty_input():
    form_data = {}
    result = validate_contact_form(form_data)
    assert result[0] == "error"
    assert result[1] == {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib deine E-Mail-Adresse ein",
        "subject": "Bitte gib einen Betreff ein",
        "message": "Bitte gib eine Nachricht ein",
        "privacy": "Bitte bestätige die Datenschutzrichtlinie"
    }