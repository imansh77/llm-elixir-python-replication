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
        "privacy": "true"
    }


class TestValidateContactFormSuccess:
    def test_valid_form_returns_ok(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result == valid_form_data

    def test_valid_form_returns_same_dict_unmodified(self, valid_form_data):
        original_copy = dict(valid_form_data)

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result is valid_form_data
        assert valid_form_data == original_copy

    def test_valid_form_with_unicode_characters(self):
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

    def test_valid_form_ignores_unknown_fields(self, valid_form_data):
        valid_form_data["extra_field"] = "some value"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result == valid_form_data

    def test_valid_form_with_whitespace_padding_in_fields(self):
        form_data = {
            "first_name": "  John  ",
            "last_name": "  Doe  ",
            "email": "  john@example.com  ",
            "subject": "  Frage  ",
            "message": "  Hallo!  ",
            "privacy": "true"
        }

        status, result = validate_contact_form(form_data)

        assert status == "ok"
        assert result == form_data


class TestValidateContactFormMissingFields:
    def test_empty_dict_returns_all_errors(self):
        status, result = validate_contact_form({})

        assert status == "error"
        assert result == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib deine E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_missing_first_name(self, valid_form_data):
        del valid_form_data["first_name"]

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_missing_last_name(self, valid_form_data):
        del valid_form_data["last_name"]

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_missing_email(self, valid_form_data):
        del valid_form_data["email"]

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"email": "Bitte gib deine E-Mail-Adresse ein"}

    def test_missing_subject(self, valid_form_data):
        del valid_form_data["subject"]

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"subject": "Bitte gib einen Betreff ein"}

    def test_missing_message(self, valid_form_data):
        del valid_form_data["message"]

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"message": "Bitte gib eine Nachricht ein"}

    def test_missing_privacy(self, valid_form_data):
        del valid_form_data["privacy"]

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}


class TestValidateContactFormBlankFields:
    def test_blank_first_name(self, valid_form_data):
        valid_form_data["first_name"] = ""

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_whitespace_only_first_name(self, valid_form_data):
        valid_form_data["first_name"] = "   "

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_blank_last_name(self, valid_form_data):
        valid_form_data["last_name"] = ""

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_whitespace_only_last_name(self, valid_form_data):
        valid_form_data["last_name"] = "\t\n"

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_blank_email(self, valid_form_data):
        valid_form_data["email"] = ""

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"email": "Bitte gib deine E-Mail-Adresse ein"}

    def test_whitespace_only_email(self, valid_form_data):
        valid_form_data["email"] = "   "

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"email": "Bitte gib deine E-Mail-Adresse ein"}

    def test_blank_subject(self, valid_form_data):
        valid_form_data["subject"] = ""

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"subject": "Bitte gib einen Betreff ein"}

    def test_whitespace_only_subject(self, valid_form_data):
        valid_form_data["subject"] = "  "

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"subject": "Bitte gib einen Betreff ein"}

    def test_blank_message(self, valid_form_data):
        valid_form_data["message"] = ""

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"message": "Bitte gib eine Nachricht ein"}

    def test_whitespace_only_message(self, valid_form_data):
        valid_form_data["message"] = "\n\t "

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"message": "Bitte gib eine Nachricht ein"}


class TestValidateContactFormEmailValidation:
    def test_invalid_email_missing_at_symbol(self, valid_form_data):
        valid_form_data["email"] = "notanemail"

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_missing_domain(self, valid_form_data):
        valid_form_data["email"] = "john@"

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_missing_local_part(self, valid_form_data):
        valid_form_data["email"] = "@example.com"

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_missing_tld(self, valid_form_data):
        valid_form_data["email"] = "john@example"

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_with_spaces(self, valid_form_data):
        valid_form_data["email"] = "john doe@example.com"

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_multiple_at_symbols(self, valid_form_data):
        valid_form_data["email"] = "john@doe@example.com"

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_empty_email_shows_blank_error_not_format_error(self, valid_form_data):
        valid_form_data["email"] = ""

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"email": "Bitte gib deine E-Mail-Adresse ein"}

    def test_valid_email_with_subdomain(self, valid_form_data):
        valid_form_data["email"] = "john@mail.example.com"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"

    def test_valid_email_with_plus_sign(self, valid_form_data):
        valid_form_data["email"] = "john+test@example.com"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"

    def test_valid_email_with_dots_in_local_part(self, valid_form_data):
        valid_form_data["email"] = "john.doe@example.com"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"

    def test_valid_email_with_numbers(self, valid_form_data):
        valid_form_data["email"] = "john123@example123.com"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"


class TestValidateContactFormPrivacyValidation:
    def test_privacy_false_fails(self, valid_form_data):
        valid_form_data["privacy"] = "false"

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_capitalized_true_fails(self, valid_form_data):
        valid_form_data["privacy"] = "True"

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_all_caps_fails(self, valid_form_data):
        valid_form_data["privacy"] = "TRUE"

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_numeric_one_fails(self, valid_form_data):
        valid_form_data["privacy"] = "1"

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_empty_string_fails(self, valid_form_data):
        valid_form_data["privacy"] = ""

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_whitespace_around_true_fails(self, valid_form_data):
        valid_form_data["privacy"] = " true "

        status, result = validate_contact_form(valid_form_data)

        assert status == "error"
        assert result == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_exact_true_succeeds(self, valid_form_data):
        valid_form_data["privacy"] = "true"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"


class TestValidateContactFormMultipleErrors:
    def test_multiple_missing_fields(self):
        form_data = {"first_name": "", "privacy": "true"}

        status, result = validate_contact_form(form_data)

        assert status == "error"
        assert result == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib deine E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein"
        }

    def test_invalid_email_and_invalid_privacy(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "false"
        }

        status, result = validate_contact_form(form_data)

        assert status == "error"
        assert result == {
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_all_fields_invalid(self):
        form_data = {
            "first_name": "",
            "last_name": "",
            "email": "invalid",
            "subject": "",
            "message": "",
            "privacy": "no"
        }

        status, result = validate_contact_form(form_data)

        assert status == "error"
        assert result == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_example_from_spec_missing_first_name(self):
        form_data = {"first_name": "", "privacy": "true"}

        status, result = validate_contact_form(form_data)

        assert status == "error"
        assert result["first_name"] == "Bitte gib deinen Vornamen ein"
        assert result["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_example_from_spec_invalid_email_and_privacy(self):
        form_data = {"email": "notanemail", "privacy": "false"}

        status, result = validate_contact_form(form_data)

        assert status == "error"
        assert result["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert result["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"


class TestValidateContactFormReturnTypes:
    def test_success_returns_tuple(self, valid_form_data):
        result = validate_contact_form(valid_form_data)

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_returns_tuple(self):
        result = validate_contact_form({})

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_is_ok_string(self, valid_form_data):
        status, _ = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert isinstance(status, str)

    def test_error_status_is_error_string(self):
        status, _ = validate_contact_form({})

        assert status == "error"
        assert isinstance(status, str)

    def test_error_map_is_dict(self):
        _, error_map = validate_contact_form({})

        assert isinstance(error_map, dict)

    def test_error_map_values_are_strings(self):
        _, error_map = validate_contact_form({})

        for value in error_map.values():
            assert isinstance(value, str)

    def test_success_result_is_dict(self, valid_form_data):
        _, result = validate_contact_form(valid_form_data)

        assert isinstance(result, dict)


class TestValidateContactFormUnknownFields:
    def test_unknown_field_does_not_cause_error(self, valid_form_data):
        valid_form_data["phone"] = "123456789"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"

    def test_unknown_field_preserved_in_output(self, valid_form_data):
        valid_form_data["phone"] = "123456789"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result["phone"] == "123456789"

    def test_multiple_unknown