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

def test_valid_form_returns_ok_and_same_data(valid_form_data):
    result = validate_contact_form(valid_form_data)
    assert result == ("ok", valid_form_data)

def test_missing_all_fields():
    result = validate_contact_form({})
    assert result[0] == "error"
    assert set(result[1].keys()) == {
        "first_name", "last_name", "email", "subject", "message", "privacy"
    }

def test_empty_fields_return_errors():
    empty_data = {k: "" for k in valid_form_data()}
    result = validate_contact_form(empty_data)
    assert result[0] == "error"
    assert all(msg.endswith("ein") or msg.startswith("Bitte bestätige") 
               for msg in result[1].values())

def test_whitespace_only_fields_return_errors():
    whitespace_data = {k: "   " for k in valid_form_data()}
    result = validate_contact_form(whitespace_data)
    assert result[0] == "error"
    assert all(msg.endswith("ein") or msg.startswith("Bitte bestätige") 
               for msg in result[1].values())

def test_invalid_email_format():
    data = valid_form_data()
    data["email"] = "notanemail"
    result = validate_contact_form(data)
    assert result == ("error", {"email": "Bitte gib eine gültige E-Mail-Adresse ein"})

def test_invalid_privacy_value():
    data = valid_form_data()
    data["privacy"] = "false"
    result = validate_contact_form(data)
    assert result == ("error", {"privacy": "Bitte bestätige die Datenschutzrichtlinie"})

def test_multiple_errors_returned_at_once():
    data = valid_form_data()
    data["first_name"] = ""
    data["email"] = "invalid"
    data["privacy"] = "nah"
    result = validate_contact_form(data)
    assert result[0] == "error"
    assert result[1] == {
        "first_name": "Bitte gib deinen Vornamen ein",
        "email": "Bitte gib eine gültige E-Mail-Adresse ein",
        "privacy": "Bitte bestätige die Datenschutzrichtlinie"
    }

def test_unknown_fields_are_ignored():
    data = valid_form_data()
    data["unknown"] = "field"
    result = validate_contact_form(data)
    assert result == ("ok", data)

def test_empty_email_shows_blank_error_not_invalid_email():
    data = valid_form_data()
    data["email"] = ""
    result = validate_contact_form(data)
    assert result[1]["email"] == "Bitte gib deine E-Mail-Adresse ein"

def test_case_sensitive_privacy():
    data = valid_form_data()
    data["privacy"] = "True"
    result = validate_contact_form(data)
    assert result[1]["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"