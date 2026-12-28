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
    result = validate_contact_form(valid_form_data)
    assert result == ("ok", valid_form_data)


def test_validate_contact_form_missing_all_fields():
    result = validate_contact_form({})
    expected_errors = {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib eine gültige E-Mail-Adresse ein",
        "subject": "Bitte gib einen Betreff ein",
        "message": "Bitte gib eine Nachricht ein",
        "privacy": "Bitte bestätige die Datenschutzrichtlinie"
    }
    assert result == ("error", expected_errors)


def test_validate_contact_form_empty_fields():
    form_data = {
        "first_name": "",
        "last_name": "   ",
        "email": "",
        "subject": "\t",
        "message": "",
        "privacy": "false"
    }
    result = validate_contact_form(form_data)
    expected_errors = {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib eine gültige E-Mail-Adresse ein",
        "subject": "Bitte gib einen Betreff ein",
        "message": "Bitte gib eine Nachricht ein",
        "privacy": "Bitte bestätige die Datenschutzrichtlinie"
    }
    assert result == ("error", expected_errors)


def test_validate_contact_form_invalid_email():
    form_data = {
        "first_name": "Max",
        "last_name": "Mustermann",
        "email": "invalid.email",
        "subject": "Test",
        "message": "Hello",
        "privacy": "true"
    }
    result = validate_contact_form(form_data)
    assert result == ("error", {"email": "Bitte gib eine gültige E-Mail-Adresse ein"})


def test_validate_contact_form_invalid_privacy():
    form_data = {
        "first_name": "Max",
        "last_name": "Mustermann",
        "email": "max@example.com",
        "subject": "Test",
        "message": "Hello",
        "privacy": "false"
    }
    result = validate_contact_form(form_data)
    assert result == ("error", {"privacy": "Bitte bestätige die Datenschutzrichtlinie"})


def test_validate_contact_form_multiple_errors():
    form_data = {
        "first_name": "",
        "last_name": "Mustermann",
        "email": "invalid",
        "subject": "",
        "message": "   ",
        "privacy": "no"
    }
    result = validate_contact_form(form_data)
    expected_errors = {
        "first_name": "Bitte gib deinen Vornamen ein",
        "email": "Bitte gib eine gültige E-Mail-Adresse ein",
        "subject": "Bitte gib einen Betreff ein",
        "message": "Bitte gib eine Nachricht ein",
        "privacy": "Bitte bestätige die Datenschutzrichtlinie"
    }
    assert result == ("error", expected_errors)


def test_validate_contact_form_extra_fields_ignored(valid_form_data):
    form_data = valid_form_data.copy()
    form_data["extra_field"] = "should be ignored"
    result = validate_contact_form(form_data)
    assert result == ("ok", valid_form_data)