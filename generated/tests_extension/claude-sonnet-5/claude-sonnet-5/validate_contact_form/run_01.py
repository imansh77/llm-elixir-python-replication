"""Comprehensive pytest test suite for validate_contact_form."""

import pytest

from implementation import validate_contact_form


@pytest.fixture
def valid_form_data():
    """Returns a fully valid contact form dictionary."""
    return {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true",
    }


class TestValidContactForm:
    """Tests for the success ('ok') path."""

    def test_valid_data_returns_ok_status(self, valid_form_data):
        status, _ = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_valid_data_returns_same_input_dict(self, valid_form_data):
        _, result = validate_contact_form(valid_form_data)
        assert result == valid_form_data

    def test_valid_data_returns_exact_same_object(self, valid_form_data):
        _, result = validate_contact_form(valid_form_data)
        assert result is valid_form_data

    def test_valid_data_with_extra_unknown_fields_is_ignored(self, valid_form_data):
        valid_form_data["extra_field"] = "should be ignored"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result == valid_form_data

    def test_valid_data_with_surrounding_whitespace_passes(self):
        data = {
            "first_name": "  Anna  ",
            "last_name": "  Muster ",
            "email": " anna@example.com ",
            "subject": " Kontakt ",
            "message": " Ich habe eine Frage. ",
            "privacy": "true",
        }
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data


class TestMissingRequiredFields:
    """Tests for missing or blank required fields."""

    def test_empty_dict_returns_all_errors(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_missing_first_name_key(self, valid_form_data):
        del valid_form_data["first_name"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_missing_last_name_key(self, valid_form_data):
        del valid_form_data["last_name"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_missing_email_key(self, valid_form_data):
        del valid_form_data["email"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"

    def test_missing_subject_key(self, valid_form_data):
        del valid_form_data["subject"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["subject"] == "Bitte gib einen Betreff ein"

    def test_missing_message_key(self, valid_form_data):
        del valid_form_data["message"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_empty_string_first_name(self, valid_form_data):
        valid_form_data["first_name"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_whitespace_only_first_name(self, valid_form_data):
        valid_form_data["first_name"] = "   "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_whitespace_only_last_name(self, valid_form_data):
        valid_form_data["last_name"] = "\t\n"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_whitespace_only_subject(self, valid_form_data):
        valid_form_data["subject"] = "  \t "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["subject"] == "Bitte gib einen Betreff ein"

    def test_whitespace_only_message(self, valid_form_data):
        valid_form_data["message"] = "   "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_whitespace_only_email_treated_as_blank(self, valid_form_data):
        valid_form_data["email"] = "   "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"


class TestEmailValidation:
    """Tests specifically targeting email format validation."""

    def test_invalid_email_missing_at_symbol(self, valid_form_data):
        valid_form_data["email"] = "notanemail"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_missing_domain_dot(self, valid_form_data):
        valid_form_data["email"] = "user@domain"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_missing_local_part(self, valid_form_data):
        valid_form_data["email"] = "@example.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_with_spaces(self, valid_form_data):
        valid_form_data["email"] = "john doe@example.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_multiple_at_symbols(self, valid_form_data):
        valid_form_data["email"] = "john@doe@example.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_empty_email_shows_blank_message_not_invalid_message(self, valid_form_data):
        valid_form_data["email"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["email"] != "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_valid_email_with_subdomain(self, valid_form_data):
        valid_form_data["email"] = "user@mail.example.com"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result["email"] == "user@mail.example.com"

    def test_valid_email_with_plus_sign(self, valid_form_data):
        valid_form_data["email"] = "user+tag@example.com"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_valid_email_with_trimmed_whitespace(self, valid_form_data):
        valid_form_data["email"] = "  anna@example.com  "
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"


class TestPrivacyValidation:
    """Tests for privacy field acceptance conditions."""

    def test_privacy_missing_key_fails(self, valid_form_data):
        del valid_form_data["privacy"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_false_string_fails(self, valid_form_data):
        valid_form_data["privacy"] = "false"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_capitalized_true_fails(self, valid_form_data):
        valid_form_data["privacy"] = "True"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_uppercase_true_fails(self, valid_form_data):
        valid_form_data["privacy"] = "TRUE"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_empty_string_fails(self, valid_form_data):
        valid_form_data["privacy"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_with_whitespace_fails(self, valid_form_data):
        valid_form_data["privacy"] = " true "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_boolean_true_fails(self, valid_form_data):
        valid_form_data["privacy"] = True
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_exact_true_string_passes(self, valid_form_data):
        valid_form_data["privacy"] = "true"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"


class TestMultipleErrors:
    """Tests scenarios with multiple simultaneous validation failures."""

    def test_all_fields_blank_returns_all_errors(self):
        data = {
            "first_name": "",
            "last_name": "",
            "email": "",
            "subject": "",
            "message": "",
            "privacy": "",
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert len(errors) == 6
        assert set(errors.keys()) == {
            "first_name",
            "last_name",
            "email",
            "subject",
            "message",
            "privacy",
        }

    def test_email_invalid_and_privacy_false_together(self):
        data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Hello",
            "message": "Hi there",
            "privacy": "false",
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert "first_name" not in errors
        assert "last_name" not in errors
        assert "subject" not in errors
        assert "message" not in errors

    def test_partial_blank_fields_only_reports_those(self):
        data = {
            "first_name": "",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "",
            "message": "Hi there",
            "privacy": "true",
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert set(errors.keys()) == {"first_name", "subject"}


class TestUnknownFields:
    """Tests to ensure unknown/extra fields are ignored during validation."""

    def test_unknown_field_does_not_cause_error(self, valid_form_data):
        valid_form_data["phone_number"] = "12345"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result["phone_number"] == "12345"

    def test_unknown_field_present_with_invalid_data_still_errors_normally(self):
        data = {
            "first_name": "",
            "unexpected_field": "some value",
            "privacy": "true",
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert "unexpected_field" not in errors
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"


class TestNonStringValues:
    """Tests behavior when field values are not strings."""

    def test_none_value_for_required_field_fails(self, valid_form_data):
        valid_form_data["first_name"] = None
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_integer_value_for_required_field_fails(self, valid_form_data):
        valid_form_data["last_name"] = 12345
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_list_value_for_required_field_fails(self, valid_form_data):
        valid_form_data["subject"] = ["not", "a", "string"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["subject"] == "Bitte gib einen Betreff ein"

    def test_none_value_for_email_fails_with_blank_message(self, valid_form_data):
        valid_form_data["email"] = None
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"


class TestReturnTypeStructure:
    """Tests verifying the shape and type of the return value."""

    def test_returns_tuple(self, valid_form_data):
        result = validate_contact_form(valid_form_data)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_ok_status_is_string_ok(self, valid_form_data):
        status, _ = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert isinstance(status, str)

    def test_error_status_is_string_error(self):
        status, _ = validate_contact_form({})
        assert status == "error"
        assert isinstance(status, str)

    def test_error_map_is_dict_of_strings(self):
        _, errors = validate_contact_form({})
        assert isinstance(errors, dict)
        for key, value in errors.items():
            assert isinstance(key, str)
            assert isinstance(value, str)


class TestExampleCallsFromSpecification:
    """Tests directly derived from specification example calls."""

    def test_example_first_name_blank(self):
        status, errors = validate_contact_form({"first_name": "", "privacy": "true"})
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert "privacy" not in errors

    def test_example_invalid_email_and_false_privacy(self):
        status, errors = validate_contact_form(
            {"email": "notanemail", "privacy": "false"}
        )
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_example_fully_valid_submission(