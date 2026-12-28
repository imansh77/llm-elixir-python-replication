import pytest
from implementation import validate_contact_form


@pytest.fixture
def valid_form_data():
    return {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "true",
    }


class TestValidateContactFormSuccess:
    def test_all_valid_fields_returns_ok(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result == valid_form_data

    def test_returns_exact_same_input_dict(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result is valid_form_data

    def test_unknown_fields_are_ignored(self, valid_form_data):
        valid_form_data["extra_field"] = "some value"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result == valid_form_data

    def test_valid_email_with_subdomain(self, valid_form_data):
        valid_form_data["email"] = "john@mail.example.com"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"

    def test_valid_email_with_plus_sign(self, valid_form_data):
        valid_form_data["email"] = "john+test@example.com"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"

    def test_fields_with_leading_trailing_whitespace_but_content_valid(self, valid_form_data):
        valid_form_data["first_name"] = "  John  "

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"


class TestValidateContactFormMissingFields:
    def test_missing_first_name_returns_error(self, valid_form_data):
        del valid_form_data["first_name"]

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_missing_last_name_returns_error(self, valid_form_data):
        del valid_form_data["last_name"]

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_missing_email_returns_error(self, valid_form_data):
        del valid_form_data["email"]

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["email"] == "Bitte gib deine E-Mail-Adresse ein"

    def test_missing_subject_returns_error(self, valid_form_data):
        del valid_form_data["subject"]

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["subject"] == "Bitte gib einen Betreff ein"

    def test_missing_message_returns_error(self, valid_form_data):
        del valid_form_data["message"]

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["message"] == "Bitte gib eine Nachricht ein"

    def test_missing_privacy_returns_error(self, valid_form_data):
        del valid_form_data["privacy"]

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_completely_empty_dict_returns_all_errors(self):
        status, error_map = validate_contact_form({})

        assert status == "error"
        assert error_map["first_name"] == "Bitte gib deinen Vornamen ein"
        assert error_map["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert error_map["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert error_map["subject"] == "Bitte gib einen Betreff ein"
        assert error_map["message"] == "Bitte gib eine Nachricht ein"
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert len(error_map) == 6


class TestValidateContactFormBlankFields:
    def test_blank_first_name_returns_error(self, valid_form_data):
        valid_form_data["first_name"] = ""

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_whitespace_only_first_name_returns_error(self, valid_form_data):
        valid_form_data["first_name"] = "   "

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_whitespace_only_last_name_returns_error(self, valid_form_data):
        valid_form_data["last_name"] = "\t\n"

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_blank_email_returns_blank_error_not_format_error(self, valid_form_data):
        valid_form_data["email"] = "   "

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["email"] == "Bitte gib deine E-Mail-Adresse ein"

    def test_blank_subject_returns_error(self, valid_form_data):
        valid_form_data["subject"] = ""

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["subject"] == "Bitte gib einen Betreff ein"

    def test_blank_message_returns_error(self, valid_form_data):
        valid_form_data["message"] = "  "

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["message"] == "Bitte gib eine Nachricht ein"


class TestValidateContactFormEmailFormat:
    def test_invalid_email_missing_at_sign(self, valid_form_data):
        valid_form_data["email"] = "notanemail"

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_missing_domain(self, valid_form_data):
        valid_form_data["email"] = "john@"

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_missing_dot(self, valid_form_data):
        valid_form_data["email"] = "john@examplecom"

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_missing_local_part(self, valid_form_data):
        valid_form_data["email"] = "@example.com"

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_with_spaces(self, valid_form_data):
        valid_form_data["email"] = "john doe@example.com"

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_with_multiple_at_signs(self, valid_form_data):
        valid_form_data["email"] = "john@doe@example.com"

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_no_tld(self, valid_form_data):
        valid_form_data["email"] = "john@example."

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"


class TestValidateContactFormPrivacy:
    def test_privacy_false_string_returns_error(self, valid_form_data):
        valid_form_data["privacy"] = "false"

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_capitalized_true_returns_error(self, valid_form_data):
        valid_form_data["privacy"] = "True"

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_all_caps_true_returns_error(self, valid_form_data):
        valid_form_data["privacy"] = "TRUE"

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_empty_string_returns_error(self, valid_form_data):
        valid_form_data["privacy"] = ""

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_with_whitespace_returns_error(self, valid_form_data):
        valid_form_data["privacy"] = " true "

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_numeric_one_returns_error(self, valid_form_data):
        valid_form_data["privacy"] = "1"

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_exact_true_string_passes(self, valid_form_data):
        valid_form_data["privacy"] = "true"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"


class TestValidateContactFormMultipleErrors:
    def test_multiple_missing_fields_returns_all_errors(self):
        form_data = {"first_name": "", "privacy": "true"}

        status, error_map = validate_contact_form(form_data)

        assert status == "error"
        assert error_map["first_name"] == "Bitte gib deinen Vornamen ein"
        assert error_map["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert error_map["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert error_map["subject"] == "Bitte gib einen Betreff ein"
        assert error_map["message"] == "Bitte gib eine Nachricht ein"
        assert "privacy" not in error_map

    def test_invalid_email_and_privacy_together(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "notanemail",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "false",
        }

        status, error_map = validate_contact_form(form_data)

        assert status == "error"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert len(error_map) == 2

    def test_all_fields_invalid_returns_all_error_keys(self):
        form_data = {
            "first_name": "",
            "last_name": "   ",
            "email": "invalid-email",
            "subject": "",
            "message": "",
            "privacy": "no",
        }

        status, error_map = validate_contact_form(form_data)

        assert status == "error"
        assert len(error_map) == 6
        assert error_map["first_name"] == "Bitte gib deinen Vornamen ein"
        assert error_map["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert error_map["subject"] == "Bitte gib einen Betreff ein"
        assert error_map["message"] == "Bitte gib eine Nachricht ein"
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"


class TestValidateContactFormEdgeCases:
    def test_email_blank_does_not_trigger_format_error(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true",
        }

        status, error_map = validate_contact_form(form_data)

        assert status == "error"
        assert error_map["email"] == "Bitte gib deine E-Mail-Adresse ein"

    def test_returns_tuple_with_two_elements(self, valid_form_data):
        result = validate_contact_form(valid_form_data)

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_status_returns_dict_error_map(self):
        status, error_map = validate_contact_form({})

        assert status == "error"
        assert isinstance(error_map, dict)

    def test_ok_status_returns_dict_input_data(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert isinstance(result, dict)

    def test_form_data_with_only_privacy_true(self):
        form_data = {"privacy": "true"}

        status, error_map = validate_contact_form(form_data)

        assert status == "error"
        assert "privacy" not in error_map
        assert len(error_map) == 5

    def test_extra_unknown_field_does_not_cause_errors(self, valid_form_data):
        valid_form_data["unexpected_key"] = ""

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"

    def test_field_with_tabs_and_newlines_only_is_blank(self, valid_form_data):
        valid_form_data["message"] = "\t\n  \t"

        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map["message"] == "Bitte gib eine Nachricht ein"

    def test_valid_message_with_special_characters(self, valid_form_data):
        valid_form_data["message"] = "Hallo! Wie geht's dir? Äöü ß"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"