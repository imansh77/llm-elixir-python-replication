"""Comprehensive pytest tests for validate_contact_form."""
import pytest
from implementation import validate_contact_form


VALID_DATA = {
    "first_name": "Anna",
    "last_name": "Muster",
    "email": "anna@example.com",
    "subject": "Kontakt",
    "message": "Ich habe eine Frage.",
    "privacy": "true",
}


class TestValidContactForm:
    """Tests for successful validation scenarios."""

    def test_all_fields_valid_returns_ok(self):
        status, result = validate_contact_form(VALID_DATA)
        assert status == "ok"
        assert result == VALID_DATA

    def test_returns_exact_same_input_dict(self):
        data = dict(VALID_DATA)
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result is data

    def test_valid_data_with_extra_unknown_fields_ignored(self):
        data = dict(VALID_DATA)
        data["extra_field"] = "should be ignored"
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data

    def test_valid_data_with_surrounding_whitespace_passes(self):
        data = dict(VALID_DATA)
        data["first_name"] = "  Anna  "
        data["last_name"] = "  Muster  "
        data["subject"] = "  Kontakt  "
        data["message"] = "  Ich habe eine Frage.  "
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data

    def test_email_with_surrounding_whitespace_is_valid(self):
        data = dict(VALID_DATA)
        data["email"] = "  anna@example.com  "
        status, result = validate_contact_form(data)
        assert status == "ok"


class TestMissingFields:
    """Tests for missing required fields."""

    def test_empty_dict_returns_all_errors(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_missing_first_name_only(self):
        data = dict(VALID_DATA)
        del data["first_name"]
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_missing_last_name_only(self):
        data = dict(VALID_DATA)
        del data["last_name"]
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_missing_email_only(self):
        data = dict(VALID_DATA)
        del data["email"]
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"email": "Bitte gib deine E-Mail-Adresse ein"}

    def test_missing_subject_only(self):
        data = dict(VALID_DATA)
        del data["subject"]
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_missing_message_only(self):
        data = dict(VALID_DATA)
        del data["message"]
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_missing_privacy_only(self):
        data = dict(VALID_DATA)
        del data["privacy"]
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}


class TestBlankFields:
    """Tests for blank or whitespace-only fields."""

    def test_blank_first_name(self):
        data = dict(VALID_DATA)
        data["first_name"] = ""
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_whitespace_only_first_name(self):
        data = dict(VALID_DATA)
        data["first_name"] = "   "
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_whitespace_only_last_name(self):
        data = dict(VALID_DATA)
        data["last_name"] = "\t\n"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_blank_subject(self):
        data = dict(VALID_DATA)
        data["subject"] = ""
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_blank_message(self):
        data = dict(VALID_DATA)
        data["message"] = ""
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_whitespace_only_message(self):
        data = dict(VALID_DATA)
        data["message"] = "     "
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_blank_email_shows_required_message_not_format_error(self):
        data = dict(VALID_DATA)
        data["email"] = ""
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"email": "Bitte gib deine E-Mail-Adresse ein"}

    def test_whitespace_only_email_shows_required_message(self):
        data = dict(VALID_DATA)
        data["email"] = "   "
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"email": "Bitte gib deine E-Mail-Adresse ein"}


class TestEmailFormatValidation:
    """Tests for email regex format validation."""

    @pytest.mark.parametrize("invalid_email", [
        "notanemail",
        "missing-at-sign.com",
        "missing-domain@",
        "@missing-local.com",
        "spaces in@email.com",
        "no-tld@domain",
        "double@@domain.com",
    ])
    def test_invalid_email_format_returns_error(self, invalid_email):
        data = dict(VALID_DATA)
        data["email"] = invalid_email
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    @pytest.mark.parametrize("valid_email", [
        "john@example.com",
        "jane.doe@sub.example.org",
        "user+tag@example.co",
        "a@b.co",
    ])
    def test_valid_email_format_passes(self, valid_email):
        data = dict(VALID_DATA)
        data["email"] = valid_email
        status, result = validate_contact_form(data)
        assert status == "ok"


class TestPrivacyValidation:
    """Tests for privacy field validation."""

    @pytest.mark.parametrize("invalid_privacy", [
        "True",
        "TRUE",
        "false",
        "1",
        "yes",
        "",
        " true",
        "true ",
        "on",
    ])
    def test_invalid_privacy_values_fail(self, invalid_privacy):
        data = dict(VALID_DATA)
        data["privacy"] = invalid_privacy
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_exact_true_string_passes(self):
        data = dict(VALID_DATA)
        data["privacy"] = "true"
        status, result = validate_contact_form(data)
        assert status == "ok"

    def test_privacy_non_string_value_fails(self):
        data = dict(VALID_DATA)
        data["privacy"] = True
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}


class TestMultipleFieldErrors:
    """Tests for scenarios where multiple fields fail validation."""

    def test_multiple_blank_fields_all_reported(self):
        data = {
            "first_name": "",
            "last_name": "",
            "email": "notanemail",
            "subject": "Test",
            "message": "Test message",
            "privacy": "false",
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie",
        }

    def test_all_fields_invalid_reports_all_errors(self):
        data = {
            "first_name": "",
            "last_name": "   ",
            "email": "bad-email",
            "subject": "",
            "message": "",
            "privacy": "false",
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert len(errors) == 6
        assert set(errors.keys()) == {
            "first_name", "last_name", "email", "subject", "message", "privacy"
        }

    def test_example_from_spec_first_name_blank(self):
        status, errors = validate_contact_form({"first_name": "", "privacy": "true"})
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert "privacy" not in errors

    def test_example_from_spec_invalid_email_and_privacy(self):
        status, errors = validate_contact_form(
            {"email": "notanemail", "privacy": "false"}
        )
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"


class TestUnknownFieldsIgnored:
    """Tests ensuring unexpected keys don't affect validation."""

    def test_extra_unknown_field_does_not_cause_error(self):
        data = dict(VALID_DATA)
        data["phone_number"] = "12345"
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data

    def test_unknown_field_in_error_case_not_in_error_map(self):
        data = dict(VALID_DATA)
        data["first_name"] = ""
        data["some_random_field"] = "value"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert "some_random_field" not in errors


class TestNonStringFieldValues:
    """Tests behavior when field values are not strings."""

    def test_none_value_for_required_field_fails(self):
        data = dict(VALID_DATA)
        data["first_name"] = None
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_integer_value_for_required_field_fails(self):
        data = dict(VALID_DATA)
        data["last_name"] = 123
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_none_value_for_email_fails_as_required(self):
        data = dict(VALID_DATA)
        data["email"] = None
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"email": "Bitte gib deine E-Mail-Adresse ein"}


class TestOutputStructure:
    """Tests validating the structure and type of return values."""

    def test_ok_result_is_tuple_of_length_two(self):
        result = validate_contact_form(VALID_DATA)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_result_is_tuple_of_length_two(self):
        result = validate_contact_form({})
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_map_values_are_strings(self):
        _, errors = validate_contact_form({})
        assert all(isinstance(v, str) for v in errors.values())

    def test_error_map_keys_are_strings(self):
        _, errors = validate_contact_form({})
        assert all(isinstance(k, str) for k in errors.keys())

    def test_ok_status_string_exact(self):
        status, _ = validate_contact_form(VALID_DATA)
        assert status == "ok"

    def test_error_status_string_exact(self):
        status, _ = validate_contact_form({})
        assert status == "error"