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

def test_valid_input_returns_ok_with_input(valid_form_data):
    result = validate_contact_form(valid_form_data)
    assert result == ("ok", valid_form_data)

def test_missing_fields_return_all_errors():
    form_data = {}
    result = validate_contact_form(form_data)
    assert result[0] == "error"
    assert len(result[1]) == 6
    assert result[1]["first_name"] == "Bitte gib deinen Vornamen ein"
    assert result[1]["last_name"] == "Bitte gib deinen Nachnamen ein"
    assert result[1]["email"] == "Bitte gib deine E-Mail-Adresse ein"
    assert result[1]["subject"] == "Bitte gib einen Betreff ein"
    assert result[1]["message"] == "Bitte gib eine Nachricht ein"
    assert result[1]["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

def test_empty_fields_return_correct_errors(valid_form_data):
    form_data = valid_form_data.copy()
    form_data["first_name"] = ""
    form_data["email"] = "  "
    result = validate_contact_form(form_data)
    assert result[0] == "error"
    assert result[1]["first_name"] == "Bitte gib deinen Vornamen ein"
    assert result[1]["email"] == "Bitte gib deine E-Mail-Adresse ein"

def test_invalid_email_format():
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
    assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

def test_invalid_privacy_values(valid_form_data):
    for value in ["false", "True", "", "1", "0"]:
        form_data = valid_form_data.copy()
        form_data["privacy"] = value
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        assert result[1]["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

def test_multiple_errors_returned_together():
    form_data = {
        "first_name": "",
        "last_name": "",
        "email": "invalid",
        "subject": "",
        "message": "",
        "privacy": "false"
    }
    result = validate_contact_form(form_data)
    assert result[0] == "error"
    assert len(result[1]) == 6

def test_extra_fields_are_ignored(valid_form_data):
    form_data = valid_form_data.copy()
    form_data["extra"] = "field"
    result = validate_contact_form(form_data)
    assert result == ("ok", form_data)

def test_whitespace_only_fields_are_invalid():
    form_data = {
        "first_name": " ",
        "last_name": "\t",
        "email": "\n",
        "subject": "  \t",
        "message": " \n ",
        "privacy": "true"
    }
    result = validate_contact_form(form_data)
    assert result[0] == "error"
    for field in ["first_name", "last_name", "email", "subject", "message"]:
        assert field in result[1]