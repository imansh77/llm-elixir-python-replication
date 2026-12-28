import pytest
from implementation import validate_contact_form


class TestValidateContactFormSuccess:
    """Tests for successful validation scenarios."""

    def test_valid_form_returns_ok(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"
        assert result == form_data

    def test_valid_form_returns_exact_same_input_dict(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"
        assert result is form_data

    def test_valid_form_with_unknown_extra_fields_ignored(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
            "unexpected_field": "some_value"
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"
        assert result == form_data

    def test_valid_form_with_leading_trailing_whitespace_in_fields(self):
        form_data = {
            "first_name": "  John  ",
            "last_name": "  Doe  ",
            "email": "john@example.com",
            "subject": "  Frage  ",
            "message": "  Hallo!  ",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"
        assert result == form_data

    def test_valid_email_formats(self):
        valid_emails = [
            "simple@example.com",
            "user.name@example.co.uk",
            "user+tag@example.io",
            "u@e.co",
        ]
        for email in valid_emails:
            form_data = {
                "first_name": "John",
                "last_name": "Doe",
                "email": email,
                "subject": "Frage",
                "message": "Hallo!",
                "privacy": "true"
            }
            status, result = validate_contact_form(form_data)
            assert status == "ok", f"Expected ok for email: {email}"


class TestValidateContactFormMissingFields:
    """Tests for missing or blank required fields."""

    def test_empty_dict_returns_all_errors(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_missing_first_name_only(self):
        form_data = {
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_missing_last_name_only(self):
        form_data = {
            "first_name": "John",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_missing_subject_only(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_missing_message_only(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_empty_string_first_name(self):
        form_data = {
            "first_name": "",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_whitespace_only_first_name(self):
        form_data = {
            "first_name": "   ",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_whitespace_only_last_name(self):
        form_data = {
            "first_name": "John",
            "last_name": "\t\n",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_whitespace_only_subject(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "   ",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_whitespace_only_message(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "   ",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_empty_email_shows_blank_message_not_format_error(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_whitespace_only_email(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "   ",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}


class TestValidateContactFormEmailFormat:
    """Tests for invalid but non-empty email formats."""

    def test_email_without_at_symbol(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_without_domain_dot(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "user@example",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_with_space(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "user name@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_with_multiple_at_symbols(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "user@@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_missing_local_part(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_missing_domain_part(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "user@",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_missing_tld(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "user@example.",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}


class TestValidateContactFormPrivacy:
    """Tests for privacy field validation."""

    def test_privacy_missing(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_false_string(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "false"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_capitalized_true(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "True"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_uppercase_true(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "TRUE"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_empty_string(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": ""
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_with_whitespace_around_true(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": " true "
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_numeric_one(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "1"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_exact_true_passes(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"


class TestValidateContactFormMultipleErrors:
    """Tests for scenarios with multiple simultaneous validation failures."""

    def test_all_fields_missing(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        assert len(errors) == 6

    def test_first_name_and_privacy_invalid(self):
        form_data = {"first_name": "", "privacy": "true"}
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert "first_name" in errors
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert "last_name" in errors
        assert "email" in errors
        assert "subject" in errors
        assert "message" in errors
        assert "privacy" not in errors

    def test_email_invalid_and_privacy_false(self):
        form_data = {"email": "notanemail", "privacy": "false"}
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert "first_name" in errors
        assert "last_name" in errors
        assert "subject" in errors
        assert "message" in errors

    def test_multiple_blank_fields_with_valid_privacy(self):
        form_data = {
            "first_name": "",
            "last_name": "",
            "email": "valid@example.com",
            "subject": "",
            "message": "Hello",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "subject": "Bitte gib einen Betreff ein",
        }

    def test_all_fields_invalid_at_once(self):
        form_data = {
            "first_name": "  ",
            "last_name": "  ",
            "email": "bad-email",
            "subject": "  ",
            "message": "  ",
            "privacy": "no"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert len(errors) == 6
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name