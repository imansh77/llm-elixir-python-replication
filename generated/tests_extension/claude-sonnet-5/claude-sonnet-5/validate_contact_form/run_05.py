"""Comprehensive pytest test cases for validate_contact_form."""
import pytest

from implementation import validate_contact_form


@pytest.fixture
def valid_form_data():
    """Fixture providing a fully valid contact form input."""
    return {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true",
    }


class TestValidateContactFormSuccess:
    """Tests for successful validation scenarios."""

    def test_valid_form_returns_ok_status(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_valid_form_returns_same_input_data(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)
        assert result is valid_form_data

    def test_valid_form_data_not_modified(self, valid_form_data):
        original_copy = dict(valid_form_data)
        validate_contact_form(valid_form_data)
        assert valid_form_data == original_copy

    def test_valid_form_with_unknown_extra_fields_ignored(self, valid_form_data):
        valid_form_data["extra_field"] = "some value"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result == valid_form_data

    def test_valid_form_with_leading_trailing_whitespace_in_fields(self, valid_form_data):
        valid_form_data["first_name"] = "  Anna  "
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"


class TestValidateContactFormMissingFields:
    """Tests for missing required fields."""

    def test_completely_empty_dict_returns_all_errors(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_missing_first_name_only(self, valid_form_data):
        del valid_form_data["first_name"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_missing_last_name_only(self, valid_form_data):
        del valid_form_data["last_name"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_missing_email_only(self, valid_form_data):
        del valid_form_data["email"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib deine E-Mail-Adresse ein"}

    def test_missing_subject_only(self, valid_form_data):
        del valid_form_data["subject"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_missing_message_only(self, valid_form_data):
        del valid_form_data["message"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_missing_privacy_only(self, valid_form_data):
        del valid_form_data["privacy"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}


class TestValidateContactFormBlankFields:
    """Tests for blank or whitespace-only field values."""

    def test_empty_string_first_name(self, valid_form_data):
        valid_form_data["first_name"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_whitespace_only_first_name(self, valid_form_data):
        valid_form_data["first_name"] = "   "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_whitespace_only_last_name(self, valid_form_data):
        valid_form_data["last_name"] = "\t\n"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_empty_string_subject(self, valid_form_data):
        valid_form_data["subject"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_whitespace_only_message(self, valid_form_data):
        valid_form_data["message"] = "     "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_empty_email_returns_blank_message_not_invalid_format(self, valid_form_data):
        valid_form_data["email"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib deine E-Mail-Adresse ein"}

    def test_whitespace_only_email_returns_blank_message(self, valid_form_data):
        valid_form_data["email"] = "   "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib deine E-Mail-Adresse ein"}


class TestValidateContactFormEmailValidation:
    """Tests for email format validation."""

    def test_email_without_at_symbol(self, valid_form_data):
        valid_form_data["email"] = "notanemail.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_without_domain(self, valid_form_data):
        valid_form_data["email"] = "user@"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_without_dot_in_domain(self, valid_form_data):
        valid_form_data["email"] = "user@domain"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_with_spaces(self, valid_form_data):
        valid_form_data["email"] = "user name@domain.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_with_multiple_at_symbols(self, valid_form_data):
        valid_form_data["email"] = "user@@domain.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_missing_local_part(self, valid_form_data):
        valid_form_data["email"] = "@domain.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_valid_email_with_subdomain(self, valid_form_data):
        valid_form_data["email"] = "user@mail.example.com"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_valid_email_with_plus_sign(self, valid_form_data):
        valid_form_data["email"] = "user+tag@example.com"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_email_with_surrounding_whitespace_is_valid(self, valid_form_data):
        valid_form_data["email"] = "  anna@example.com  "
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"


class TestValidateContactFormPrivacyValidation:
    """Tests for privacy field exact match validation."""

    def test_privacy_false_string(self, valid_form_data):
        valid_form_data["privacy"] = "false"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_capitalized_true(self, valid_form_data):
        valid_form_data["privacy"] = "True"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_all_caps_true(self, valid_form_data):
        valid_form_data["privacy"] = "TRUE"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_empty_string(self, valid_form_data):
        valid_form_data["privacy"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_with_whitespace(self, valid_form_data):
        valid_form_data["privacy"] = " true "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_boolean_true_value(self, valid_form_data):
        valid_form_data["privacy"] = True
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_exact_true_passes(self, valid_form_data):
        valid_form_data["privacy"] = "true"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"


class TestValidateContactFormMultipleErrors:
    """Tests for scenarios with multiple simultaneous validation failures."""

    def test_multiple_missing_fields_all_reported(self):
        form_data = {"first_name": "", "privacy": "true"}
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert "privacy" not in errors

    def test_invalid_email_and_privacy_together(self):
        form_data = {"email": "notanemail", "privacy": "false"}
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_all_fields_invalid_returns_six_errors(self):
        form_data = {
            "first_name": "",
            "last_name": "",
            "email": "invalid",
            "subject": "",
            "message": "",
            "privacy": "no",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert len(errors) == 6

    def test_only_privacy_invalid_when_rest_valid(self, valid_form_data):
        valid_form_data["privacy"] = "no"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}


class TestValidateContactFormEdgeCases:
    """Tests for edge cases and non-standard inputs."""

    def test_non_string_value_for_first_name(self, valid_form_data):
        valid_form_data["first_name"] = 12345
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_none_value_for_email(self, valid_form_data):
        valid_form_data["email"] = None
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"

    def test_none_value_for_privacy(self, valid_form_data):
        valid_form_data["privacy"] = None
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_unknown_fields_do_not_cause_errors(self, valid_form_data):
        valid_form_data["phone_number"] = ""
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_returned_error_map_has_string_values(self, valid_form_data):
        valid_form_data["first_name"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        for value in errors.values():
            assert isinstance(value, str)

    def test_returned_tuple_has_two_elements_on_success(self, valid_form_data):
        result = validate_contact_form(valid_form_data)
        assert len(result) == 2

    def test_returned_tuple_has_two_elements_on_error(self):
        result = validate_contact_form({})
        assert len(result) == 2

    def test_status_is_string_type(self, valid_form_data):
        status, _ = validate_contact_form(valid_form_data)
        assert isinstance(status, str)

    def test_message_with_special_characters_is_valid(self, valid_form_data):
        valid_form_data["message"] = "Hällo! Wie geht's? Äöü ß 123 @#$%"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_long_valid_input_passes(self, valid_form_data):
        valid_form_data["message"] = "A" * 10000
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"