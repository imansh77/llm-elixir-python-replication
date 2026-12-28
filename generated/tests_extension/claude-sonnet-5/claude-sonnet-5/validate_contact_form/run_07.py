"""Comprehensive pytest test suite for validate_contact_form."""

import pytest

from implementation import (
    validate_contact_form,
    EMAIL_INVALID_MESSAGE,
    PRIVACY_MESSAGE,
    REQUIRED_FIELD_MESSAGES,
)


@pytest.fixture
def valid_form_data():
    """Fixture providing a fully valid contact form submission."""
    return {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "true",
    }


class TestValidContactForm:
    """Tests for successful validation scenarios."""

    def test_valid_data_returns_ok_status(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_valid_data_returns_same_input_dict(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)
        assert result == valid_form_data

    def test_valid_data_is_not_modified(self, valid_form_data):
        original_copy = dict(valid_form_data)
        validate_contact_form(valid_form_data)
        assert valid_form_data == original_copy

    def test_valid_data_with_extra_unknown_fields_still_ok(self, valid_form_data):
        valid_form_data["unexpected_field"] = "some_value"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result == valid_form_data

    def test_valid_data_with_surrounding_whitespace_in_fields(self):
        data = {
            "first_name": "  Anna  ",
            "last_name": "  Muster ",
            "email": "anna@example.com",
            "subject": " Kontakt ",
            "message": " Ich habe eine Frage. ",
            "privacy": "true",
        }
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data

    def test_valid_email_formats(self):
        emails = [
            "simple@example.com",
            "user.name@example.co.uk",
            "user+tag@example.org",
            "u@x.io",
        ]
        for email in emails:
            data = {
                "first_name": "A",
                "last_name": "B",
                "email": email,
                "subject": "S",
                "message": "M",
                "privacy": "true",
            }
            status, result = validate_contact_form(data)
            assert status == "ok", f"Expected ok for email: {email}"


class TestMissingFields:
    """Tests for missing required fields."""

    def test_completely_empty_dict_returns_all_errors(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        assert errors["first_name"] == REQUIRED_FIELD_MESSAGES["first_name"]
        assert errors["last_name"] == REQUIRED_FIELD_MESSAGES["last_name"]
        assert errors["email"] == REQUIRED_FIELD_MESSAGES["email"]
        assert errors["subject"] == REQUIRED_FIELD_MESSAGES["subject"]
        assert errors["message"] == REQUIRED_FIELD_MESSAGES["message"]
        assert errors["privacy"] == PRIVACY_MESSAGE

    def test_missing_first_name_only(self, valid_form_data):
        del valid_form_data["first_name"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["first_name"] == REQUIRED_FIELD_MESSAGES["first_name"]
        assert "last_name" not in errors
        assert "email" not in errors

    def test_missing_last_name_only(self, valid_form_data):
        del valid_form_data["last_name"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["last_name"] == REQUIRED_FIELD_MESSAGES["last_name"]

    def test_missing_email_only(self, valid_form_data):
        del valid_form_data["email"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == REQUIRED_FIELD_MESSAGES["email"]

    def test_missing_subject_only(self, valid_form_data):
        del valid_form_data["subject"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["subject"] == REQUIRED_FIELD_MESSAGES["subject"]

    def test_missing_message_only(self, valid_form_data):
        del valid_form_data["message"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["message"] == REQUIRED_FIELD_MESSAGES["message"]

    def test_missing_privacy_only(self, valid_form_data):
        del valid_form_data["privacy"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == PRIVACY_MESSAGE


class TestBlankFields:
    """Tests for blank (empty string or whitespace-only) fields."""

    def test_empty_string_first_name(self, valid_form_data):
        valid_form_data["first_name"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["first_name"] == REQUIRED_FIELD_MESSAGES["first_name"]

    def test_whitespace_only_first_name(self, valid_form_data):
        valid_form_data["first_name"] = "   "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["first_name"] == REQUIRED_FIELD_MESSAGES["first_name"]

    def test_whitespace_only_last_name(self, valid_form_data):
        valid_form_data["last_name"] = "\t\t"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["last_name"] == REQUIRED_FIELD_MESSAGES["last_name"]

    def test_whitespace_only_subject(self, valid_form_data):
        valid_form_data["subject"] = "\n"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["subject"] == REQUIRED_FIELD_MESSAGES["subject"]

    def test_whitespace_only_message(self, valid_form_data):
        valid_form_data["message"] = "  \n  "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["message"] == REQUIRED_FIELD_MESSAGES["message"]

    def test_blank_email_gives_blank_message_not_format_error(self, valid_form_data):
        valid_form_data["email"] = "   "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == REQUIRED_FIELD_MESSAGES["email"]
        assert errors["email"] != EMAIL_INVALID_MESSAGE

    def test_empty_email_gives_blank_message_not_format_error(self, valid_form_data):
        valid_form_data["email"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == REQUIRED_FIELD_MESSAGES["email"]


class TestInvalidEmailFormat:
    """Tests for invalid but non-empty email formats."""

    def test_email_without_at_symbol(self, valid_form_data):
        valid_form_data["email"] = "notanemail"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == EMAIL_INVALID_MESSAGE

    def test_email_without_domain(self, valid_form_data):
        valid_form_data["email"] = "user@"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == EMAIL_INVALID_MESSAGE

    def test_email_without_local_part(self, valid_form_data):
        valid_form_data["email"] = "@example.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == EMAIL_INVALID_MESSAGE

    def test_email_without_dot_in_domain(self, valid_form_data):
        valid_form_data["email"] = "user@example"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == EMAIL_INVALID_MESSAGE

    def test_email_with_spaces(self, valid_form_data):
        valid_form_data["email"] = "user name@example.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == EMAIL_INVALID_MESSAGE

    def test_email_with_multiple_at_symbols(self, valid_form_data):
        valid_form_data["email"] = "user@@example.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == EMAIL_INVALID_MESSAGE

    def test_email_with_at_after_dot_missing_domain_part(self, valid_form_data):
        valid_form_data["email"] = "user@ example.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == EMAIL_INVALID_MESSAGE


class TestPrivacyField:
    """Tests specific to the privacy field validation."""

    def test_privacy_exactly_true_passes(self, valid_form_data):
        valid_form_data["privacy"] = "true"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_privacy_capitalized_true_fails(self, valid_form_data):
        valid_form_data["privacy"] = "True"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == PRIVACY_MESSAGE

    def test_privacy_all_caps_true_fails(self, valid_form_data):
        valid_form_data["privacy"] = "TRUE"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == PRIVACY_MESSAGE

    def test_privacy_false_string_fails(self, valid_form_data):
        valid_form_data["privacy"] = "false"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == PRIVACY_MESSAGE

    def test_privacy_empty_string_fails(self, valid_form_data):
        valid_form_data["privacy"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == PRIVACY_MESSAGE

    def test_privacy_with_whitespace_fails(self, valid_form_data):
        valid_form_data["privacy"] = " true "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == PRIVACY_MESSAGE

    def test_privacy_numeric_one_fails(self, valid_form_data):
        valid_form_data["privacy"] = "1"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == PRIVACY_MESSAGE

    def test_privacy_yes_fails(self, valid_form_data):
        valid_form_data["privacy"] = "yes"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == PRIVACY_MESSAGE


class TestMultipleErrors:
    """Tests for scenarios with multiple simultaneous validation failures."""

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
        assert errors["first_name"] == REQUIRED_FIELD_MESSAGES["first_name"]
        assert errors["last_name"] == REQUIRED_FIELD_MESSAGES["last_name"]
        assert errors["email"] == REQUIRED_FIELD_MESSAGES["email"]
        assert errors["subject"] == REQUIRED_FIELD_MESSAGES["subject"]
        assert errors["message"] == REQUIRED_FIELD_MESSAGES["message"]
        assert errors["privacy"] == PRIVACY_MESSAGE

    def test_invalid_email_and_privacy_false(self):
        data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Subject",
            "message": "Message",
            "privacy": "false",
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {
            "email": EMAIL_INVALID_MESSAGE,
            "privacy": PRIVACY_MESSAGE,
        }

    def test_partial_fields_with_multiple_errors(self):
        data = {"first_name": "", "privacy": "true"}
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["first_name"] == REQUIRED_FIELD_MESSAGES["first_name"]
        assert errors["last_name"] == REQUIRED_FIELD_MESSAGES["last_name"]
        assert errors["email"] == REQUIRED_FIELD_MESSAGES["email"]
        assert errors["subject"] == REQUIRED_FIELD_MESSAGES["subject"]
        assert errors["message"] == REQUIRED_FIELD_MESSAGES["message"]
        assert "privacy" not in errors

    def test_example_from_spec_first_name_blank(self):
        status, errors = validate_contact_form({"first_name": "", "privacy": "true"})
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_example_from_spec_invalid_email_and_privacy(self):
        status, errors = validate_contact_form(
            {"email": "notanemail", "privacy": "false"}
        )
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"


class TestUnknownFieldsIgnored:
    """Tests to ensure unknown/extra fields do not affect validation."""

    def test_unknown_field_ignored_on_success(self, valid_form_data):
        valid_form_data["extra_field"] = "irrelevant"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result["extra_field"] == "irrelevant"

    def test_unknown_field_ignored_on_failure(self):
        data = {"privacy": "false", "random_key": "random_value"}
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert "random_key" not in errors


class TestNonStringValues:
    """Tests for non-string values in fields (type safety edge cases)."""

    def test_none_value_for_first_name_fails(self, valid_form_data):
        valid_form_data["first_name"] = None
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["first_name"] == REQUIRED_FIELD_MESSAGES["first_name"]

    def test_integer_value_for_email_fails(self, valid_form_data):
        valid_form_data["email"] = 12345
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == REQUIRED_FIELD_MESSAGES["email"]

    def test_none_value_for_message_fails(self, valid_form_data):
        valid_form_data["message"] = None
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["message"] == REQUIRED_FIELD_MESSAGES["message"]

    def test_list_value_for_subject_fails(self, valid_form_data):
        valid_form_data["subject"] = ["not", "a", "string"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["subject"] == REQUIRED_FIELD_MESSAGES["subject"]


class TestReturnTypes:
    """Tests to verify the correct types are returned."""

    def test_success_returns_tuple