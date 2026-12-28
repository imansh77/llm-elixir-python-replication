import pytest
from implementation import validate_contact_form

def test_valid_form():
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

def test_missing_fields():
    form_data = {"first_name": "", "privacy": "true"}
    result = validate_contact_form(form_data)
    expected_errors = {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib deine E-Mail ein",
        "subject": "Bitte gib deinen Betreff ein",
        "message": "Bitte gib deine Nachricht ein"
    }
    assert result == ("error", expected_errors)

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
    expected_errors = {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib eine gültige E-Mail-Adresse ein",
        "subject": "Bitte gib deinen Betreff ein",
        "message": "Bitte gib deine Nachricht ein",
        "privacy": "Bitte bestätige die Datenschutzrichtlinie"
    }
    assert result == ("error", expected_errors)

def test_whitespace_fields():
    form_data = {
        "first_name": "   ",
        "last_name": "   ",
        "email": "   ",
        "subject": "   ",
        "message": "   ",
        "privacy": "true"
    }
    result = validate_contact_form(form_data)
    expected_errors = {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib deine E-Mail ein",
        "subject": "Bitte gib deinen Betreff ein",
        "message": "Bitte gib deine Nachricht ein"
    }
    assert result == ("error", expected_errors)

def test_unknown_fields_ignored():
    form_data = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "true",
        "unknown_field": "value"
    }
    result = validate_contact_form(form_data)
    assert result == ("ok", form_data)