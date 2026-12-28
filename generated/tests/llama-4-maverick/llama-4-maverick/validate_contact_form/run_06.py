# test_implementation.py
import pytest
from implementation import validate_contact_form

def test_validate_contact_form_valid_input():
    valid_input = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    result, data = validate_contact_form(valid_input)
    assert result == "ok"
    assert data == valid_input

def test_validate_contact_form_missing_fields():
    form_data = {}
    result, error_map = validate_contact_form(form_data)
    assert result == "error"
    expected_errors = {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib deine E-Mail-Adresse ein",
        "subject": "Bitte gib einen Betreff ein",
        "message": "Bitte gib eine Nachricht ein",
        "privacy": "Bitte bestätige die Datenschutzrichtlinie"
    }
    assert error_map == expected_errors

def test_validate_contact_form_blank_fields():
    form_data = {
        "first_name": "   ",
        "last_name": "",
        "email": "   ",
        "subject": "",
        "message": "   ",
        "privacy": "true"
    }
    result, error_map = validate_contact_form(form_data)
    assert result == "error"
    expected_errors = {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib deine E-Mail-Adresse ein",
        "subject": "Bitte gib einen Betreff ein",
        "message": "Bitte gib eine Nachricht ein"
    }
    assert error_map == expected_errors

def test_validate_contact_form_invalid_email():
    form_data = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "notanemail",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    result, error_map = validate_contact_form(form_data)
    assert result == "error"
    assert "email" in error_map
    assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

def test_validate_contact_form_invalid_privacy():
    form_data = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "false"
    }
    result, error_map = validate_contact_form(form_data)
    assert result == "error"
    assert "privacy" in error_map
    assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

def test_validate_contact_form_multiple_errors():
    form_data = {
        "first_name": "",
        "last_name": "",
        "email": "notanemail",
        "subject": "",
        "message": "",
        "privacy": "false"
    }
    result, error_map = validate_contact_form(form_data)
    assert result == "error"
    expected_errors = {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib eine gültige E-Mail-Adresse ein",
        "subject": "Bitte gib einen Betreff ein",
        "message": "Bitte gib eine Nachricht ein",
        "privacy": "Bitte bestätige die Datenschutzrichtlinie"
    }
    assert error_map == expected_errors

def test_validate_contact_form_unknown_fields_ignored():
    form_data = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true",
        "unknown_field": "value"
    }
    result, data = validate_contact_form(form_data)
    assert result == "ok"
    assert data == form_data

def test_validate_contact_form_empty_email_not_validated():
    form_data = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    result, error_map = validate_contact_form(form_data)
    assert result == "error"
    assert "email" in error_map
    assert error_map["email"] == "Bitte gib deine E-Mail-Adresse ein"

class TestValidateContactFormEdgeCases:
    @pytest.mark.parametrize("email", ["@example.com", "anna@", "anna@example", "anna.example.com"])
    def test_validate_contact_form_invalid_email_formats(self, email):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": email,
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        result, error_map = validate_contact_form(form_data)
        assert result == "error"
        assert "email" in error_map
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    @pytest.mark.parametrize("privacy", ["true", "false", "True", "TRUE", "1", "0"])
    def test_validate_contact_form_privacy_exact_match(self, privacy):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": privacy
        }
        result, error_map = validate_contact_form(form_data)
        if privacy == "true":
            assert result == "ok"
        else:
            assert result == "error"
            assert "privacy" in error_map
            assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"