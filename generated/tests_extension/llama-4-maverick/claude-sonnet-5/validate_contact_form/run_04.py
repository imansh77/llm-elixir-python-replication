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

def test_validate_contact_form_missing_required_fields():
    form_data = {}
    result, errors = validate_contact_form(form_data)
    assert result == "error"
    assert set(errors.keys()) == set(["first_name", "last_name", "email", "subject", "message", "privacy"])

def test_validate_contact_form_blank_required_fields():
    form_data = {
        "first_name": " ",
        "last_name": "",
        "email": "   ",
        "subject": "\t",
        "message": "\n",
        "privacy": "true"
    }
    result, errors = validate_contact_form(form_data)
    assert result == "error"
    assert set(errors.keys()) == set(["first_name", "last_name", "email", "subject", "message"])

def test_validate_contact_form_invalid_email():
    form_data = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "notanemail",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "true"
    }
    result, errors = validate_contact_form(form_data)
    assert result == "error"
    assert "email" in errors

def test_validate_contact_form_invalid_privacy():
    form_data = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "false"
    }
    result, errors = validate_contact_form(form_data)
    assert result == "error"
    assert "privacy" in errors

def test_validate_contact_form_multiple_errors():
    form_data = {
        "first_name": "",
        "last_name": "",
        "email": "notanemail",
        "subject": "",
        "message": "",
        "privacy": "false"
    }
    result, errors = validate_contact_form(form_data)
    assert result == "error"
    assert set(errors.keys()) == set(["first_name", "last_name", "email", "subject", "message", "privacy"])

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

def test_validate_contact_form_empty_email_not_validated_against_regex():
    form_data = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "true"
    }
    result, errors = validate_contact_form(form_data)
    assert result == "error"
    assert "email" in errors
    assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"

def test_validate_contact_form_non_string_values():
    form_data = {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": 123  # Non-string value
    }
    result, errors = validate_contact_form(form_data)
    assert result == "error"
    assert "privacy" in errors

class TestValidateContactFormEdgeCases:
    @pytest.mark.parametrize("email", ["@example.com", "john@", "john@example", "john.example.com"])
    def test_validate_contact_form_invalid_email_formats(self, email):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": email,
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        result, errors = validate_contact_form(form_data)
        assert result == "error"
        assert "email" in errors

    @pytest.mark.parametrize("privacy", ["True", "true ", " true", "TRUE"])
    def test_validate_contact_form_invalid_privacy_values(self, privacy):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": privacy
        }
        result, errors = validate_contact_form(form_data)
        assert result == "error"
        assert "privacy" in errors