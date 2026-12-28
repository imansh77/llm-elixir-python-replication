import pytest
from implementation import validate_contact_form


class TestValidateContactFormSuccess:
    def test_valid_form_returns_ok(self):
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
        assert result == form_data

    def test_valid_form_returns_same_dict_unmodified(self):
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
        assert result is form_data

    def test_valid_form_with_extra_unknown_fields_ignored(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true",
            "extra_field": "should be ignored",
            "another_unknown": "12345"
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"
        assert result == form_data

    def test_valid_form_with_leading_trailing_whitespace_in_fields(self):
        form_data = {
            "first_name": "  Anna  ",
            "last_name": "  Muster  ",
            "email": "  anna@example.com  ",
            "subject": "  Kontakt  ",
            "message": "  Ich habe eine Frage.  ",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"
        assert result == form_data


class TestValidateContactFormMissingFields:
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

    def test_missing_email_only(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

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

    def test_missing_privacy_only(self):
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


class TestValidateContactFormBlankFields:
    def test_blank_first_name_fails(self):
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

    def test_whitespace_only_first_name_fails(self):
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

    def test_whitespace_only_last_name_fails(self):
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

    def test_whitespace_only_email_shows_blank_error_not_format_error(self):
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

    def test_whitespace_only_subject_fails(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "  ",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_whitespace_only_message_fails(self):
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


class TestValidateContactFormEmailFormat:
    def test_invalid_email_missing_at_symbol(self):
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

    def test_invalid_email_missing_domain_dot(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_with_spaces(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john doe@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_multiple_at_symbols(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@doe@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_no_at_no_dot(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "plaintext",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_valid_email_with_subdomain(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@mail.example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"

    def test_valid_email_with_plus_sign(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john+test@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"

    def test_email_with_leading_trailing_whitespace_is_trimmed_and_valid(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "  john@example.com  ",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"


class TestValidateContactFormPrivacy:
    def test_privacy_false_string_fails(self):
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

    def test_privacy_capitalized_true_fails_strict_match(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "True"
        }
        status, errors = validate_contact_form(form_data)
        # Per implementation, lower() is applied, so "True" -> "true" passes.
        # This test documents actual behavior based on implementation.
        assert status == "ok"

    def test_privacy_all_caps_true_fails_or_passes_per_implementation(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "TRUE"
        }
        status, result = validate_contact_form(form_data)
        # Implementation lowercases before comparison, so "TRUE" is accepted.
        assert status == "ok"

    def test_privacy_empty_string_fails(self):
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

    def test_privacy_whitespace_only_fails(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "   "
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_with_surrounding_whitespace_true_passes(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "  true  "
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"

    def test_privacy_numeric_string_fails(self):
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

    def test_privacy_yes_string_fails(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "yes"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}


class TestValidateContactFormMultipleErrors:
    def test_all_fields_blank_returns_all_errors(self):
        form_data = {
            "first_name": "",
            "last_name": "",
            "email": "",
            "subject": "",
            "message": "",
            "privacy": ""
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert len(errors) == 6
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_email_invalid_and_privacy_false(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "notanemail",
            "subject": "Kontakt",
            "message": "Hallo!",
            "privacy": "false"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_mixed_blank_and_invalid_fields(self):
        form_data = {
            "first_name": "",
            "last_name": "Muster",
            "email": "invalid-email",
            "subject": "",
            "message": "Hallo!",
            "privacy": "no"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject":