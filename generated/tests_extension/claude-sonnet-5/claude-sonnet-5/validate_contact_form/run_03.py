"""Comprehensive pytest test cases for validate_contact_form."""

import pytest

from implementation import validate_contact_form


class TestValidContactForm:
    """Tests for successful validation cases."""

    def test_valid_form_returns_ok_status(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true",
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"

    def test_valid_form_returns_same_input_data(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true",
        }
        status, result = validate_contact_form(form_data)
        assert result is form_data

    def test_valid_form_with_extra_unknown_fields_ignored(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
            "unexpected_field": "some value",
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"
        assert result == form_data

    def test_valid_form_with_whitespace_padded_fields(self):
        form_data = {
            "first_name": "  John  ",
            "last_name": "  Doe  ",
            "email": "  john@example.com  ",
            "subject": "  Frage  ",
            "message": "  Hallo!  ",
            "privacy": "true",
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"
        assert result == form_data


class TestBlankFieldValidation:
    """Tests for blank/missing/whitespace-only field validation."""

    @pytest.mark.parametrize(
        "field,expected_message",
        [
            ("first_name", "Bitte gib deinen Vornamen ein"),
            ("last_name", "Bitte gib deinen Nachnamen ein"),
            ("email", "Bitte gib deine E-Mail-Adresse ein"),
            ("subject", "Bitte gib einen Betreff ein"),
            ("message", "Bitte gib eine Nachricht ein"),
        ],
    )
    def test_missing_field_produces_correct_error(self, field, expected_message):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        del form_data[field]
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors[field] == expected_message

    @pytest.mark.parametrize(
        "field,expected_message",
        [
            ("first_name", "Bitte gib deinen Vornamen ein"),
            ("last_name", "Bitte gib deinen Nachnamen ein"),
            ("email", "Bitte gib deine E-Mail-Adresse ein"),
            ("subject", "Bitte gib einen Betreff ein"),
            ("message", "Bitte gib eine Nachricht ein"),
        ],
    )
    def test_empty_string_field_produces_correct_error(self, field, expected_message):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        form_data[field] = ""
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors[field] == expected_message

    @pytest.mark.parametrize(
        "field,expected_message",
        [
            ("first_name", "Bitte gib deinen Vornamen ein"),
            ("last_name", "Bitte gib deinen Nachnamen ein"),
            ("email", "Bitte gib deine E-Mail-Adresse ein"),
            ("subject", "Bitte gib einen Betreff ein"),
            ("message", "Bitte gib eine Nachricht ein"),
        ],
    )
    def test_whitespace_only_field_produces_correct_error(self, field, expected_message):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        form_data[field] = "   "
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors[field] == expected_message

    def test_whitespace_only_field_with_tabs_and_newlines(self):
        form_data = {
            "first_name": "\t\n  \t",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"


class TestEmailValidation:
    """Tests for email format validation."""

    def test_invalid_email_missing_at_symbol(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_missing_domain_dot(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@examplecom",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_with_spaces(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john doe@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_multiple_at_symbols(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@doe@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_valid_email_with_plus_sign(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john+tag@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"

    def test_valid_email_with_subdomain(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@mail.example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"

    def test_blank_email_only_shows_blank_error_not_invalid_email_error(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["email"] != "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_whitespace_only_email_shows_blank_error(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "   ",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"


class TestPrivacyValidation:
    """Tests for the privacy agreement field."""

    def test_privacy_missing_produces_error(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_false_string_produces_error(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "false",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    @pytest.mark.parametrize(
        "privacy_value",
        ["True", "TRUE", "1", "yes", "on", " true", "true ", ""],
    )
    def test_privacy_variant_values_fail(self, privacy_value):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": privacy_value,
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_exact_true_string_passes(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"
        assert "privacy" not in (result if isinstance(result, dict) and status == "error" else {})


class TestMultipleErrors:
    """Tests for scenarios with multiple simultaneous validation failures."""

    def test_all_fields_missing_produces_all_errors(self):
        form_data = {}
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib deine E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie",
        }

    def test_partial_errors_first_name_and_privacy(self):
        form_data = {"first_name": "", "privacy": "true"}
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert "privacy" not in errors

    def test_invalid_email_and_privacy_false(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "false",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert len(errors) == 2

    def test_example_from_spec_email_and_privacy_error(self):
        form_data = {"email": "notanemail", "privacy": "false"}
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"


class TestUnknownFieldsIgnored:
    """Tests confirming unknown fields do not affect validation."""

    def test_unknown_field_in_valid_form_does_not_cause_error(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
            "random_extra": "ignored",
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"
        assert result == form_data

    def test_unknown_field_alone_does_not_satisfy_required_fields(self):
        form_data = {"random_extra": "value"}
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert "random_extra" not in errors


class TestReturnTypes:
    """Tests to verify structural correctness of return values."""

    def test_success_returns_tuple_of_length_two(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        result = validate_contact_form(form_data)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_returns_tuple_of_length_two(self):
        form_data = {}
        result = validate_contact_form(form_data)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_map_is_dict_with_string_values(self):
        form_data = {}
        status, errors = validate_contact_form(form_data)
        assert isinstance(errors, dict)
        for key, value in errors.items():
            assert isinstance(key, str)
            assert isinstance(value, str)

    def test_success_status_is_ok_string(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, _ = validate_contact_form(form_data)
        assert status == "ok"

    def test_error_status_is_error_string(self):
        status, _ = validate_contact_form({})
        assert status == "error"


class TestNonStringValues:
    """Tests for handling of non-string field values (robustness)."""

    def test_none_value_for_field_treated_as_blank(self):
        form_data = {
            "first_name": None,
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_integer_value_for_field_treated_as_blank(self):
        form_data = {
            "first_name": 123,
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"