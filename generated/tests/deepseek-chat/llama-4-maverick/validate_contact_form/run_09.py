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

def test_valid_form_returns_ok(valid_form_data):
    status, data = validate_contact_form(valid_form_data)
    assert status == "ok"
    assert data == valid_form_data

def test_missing_fields_return_all_errors():
    status, errors = validate_contact_form({})
    assert status == "error"
    assert errors == {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib deine E-Mail-Adresse ein",
        "subject": "Bitte gib einen Betreff ein",
        "message": "Bitte gib eine Nachricht ein",
        "privacy": "Bitte bestätige die Datenschutzrichtlinie"
    }

def test_blank_fields_return_errors():
    status, errors = validate_contact_form({
        "first_name": "",
        "last_name": "  ",
        "email": "",
        "subject": " ",
        "message": "\t",
        "privacy": "true"
    })
    assert status == "error"
    assert errors == {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib deine E-Mail-Adresse ein",
        "subject": "Bitte gib einen Betreff ein",
        "message": "Bitte gib eine Nachricht ein"
    }

def test_invalid_email_format_returns_error(valid_form_data):
    valid_form_data["email"] = "notanemail"
    status, errors = validate_contact_form(valid_form_data)
    assert status == "error"
    assert errors == {
        "email": "Bitte gib eine gültige E-Mail-Adresse ein"
    }

def test_invalid_privacy_value_returns_error(valid_form_data):
    test_cases = [
        ("false", "Bitte bestätige die Datenschutzrichtlinie"),
        ("True", "Bitte bestätige die Datenschutzrichtlinie"),
        ("1", "Bitte bestätige die Datenschutzrichtlinie"),
        ("", "Bitte bestätige die Datenschutzrichtlinie"),
        (None, "Bitte bestätige die Datenschutzrichtlinie")
    ]

    for privacy_value, expected_error in test_cases:
        valid_form_data["privacy"] = privacy_value
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"privacy": expected_error}

def test_form_with_extra_fields_is_ok(valid_form_data):
    valid_form_data["extra_field"] = "ignored"
    status, data = validate_contact_form(valid_form_data)
    assert status == "ok"
    del valid_form_data["extra_field"]
    assert data == valid_form_data

def test_multiple_errors_returned_at_once():
    form_data = {
        "first_name": "",
        "last_name": "",
        "email": "invalid",
        "subject": "some subject",
        "message": "",
        "privacy": "false"
    }
    status, errors = validate_contact_form(form_data)
    assert status == "error"
    assert errors == {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib eine gültige E-Mail-Adresse ein",
        "message": "Bitte gib eine Nachricht ein",
        "privacy": "Bitte bestätige die Datenschutzrichtlinie"
    }