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
        original = dict(valid_form_data)
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result is valid_form_data
        assert valid_form_data == original

    def test_valid_form_with_unicode_characters(self):
        data = {
            "first_name": "Änna",
            "last_name": "Müster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data

    def test_valid_form_with_extra_unknown_fields_ignored(self, valid_form_data):
        data = dict(valid_form_data)
        data["extra_field"] = "should be ignored"
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data

    def test_valid_form_with_leading_trailing_whitespace_in_values(self):
        data = {
            "first_name": " John ",
            "last_name": " Doe ",
            "email": "john@example.com",
            "subject": " Frage ",
            "message": " Hallo! ",
            "privacy": "true"
        }
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data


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

    def test_missing_first_name_only(self, valid_form_data):
        data = dict(valid_form_data)
        del data["first_name"]
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_missing_last_name_only(self, valid_form_data):
        data = dict(valid_form_data)
        del data["last_name"]
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_missing_email_only(self, valid_form_data):
        data = dict(valid_form_data)
        del data["email"]
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_missing_subject_only(self, valid_form_data):
        data = dict(valid_form_data)
        del data["subject"]
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_missing_message_only(self, valid_form_data):
        data = dict(valid_form_data)
        del data["message"]
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_missing_privacy_only(self, valid_form_data):
        data = dict(valid_form_data)
        del data["privacy"]
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}


class TestValidateContactFormBlankFields:
    def test_blank_first_name(self, valid_form_data):
        data = dict(valid_form_data)
        data["first_name"] = ""
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_whitespace_only_first_name(self, valid_form_data):
        data = dict(valid_form_data)
        data["first_name"] = "   "
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_whitespace_only_last_name(self, valid_form_data):
        data = dict(valid_form_data)
        data["last_name"] = "\t\n"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_blank_email(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = ""
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_whitespace_only_email_only_shows_blank_error(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "   "
        status, errors = validate_contact_form(data)
        assert status == "error"
        # Should only have one email error, not duplicated
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_blank_subject(self, valid_form_data):
        data = dict(valid_form_data)
        data["subject"] = ""
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_blank_message(self, valid_form_data):
        data = dict(valid_form_data)
        data["message"] = ""
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}


class TestValidateContactFormEmailFormat:
    def test_email_without_at_symbol(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "notanemail"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_without_domain(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "john@"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_without_dot_in_domain(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "john@example"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_with_spaces(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "john doe@example.com"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_with_multiple_at_symbols(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "john@doe@example.com"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_missing_local_part(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "@example.com"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_valid_email_with_subdomain(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "john@mail.example.com"
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data

    def test_valid_email_with_plus_sign(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "john+test@example.com"
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data


class TestValidateContactFormPrivacy:
    def test_privacy_false_string(self, valid_form_data):
        data = dict(valid_form_data)
        data["privacy"] = "false"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_capitalized_true_fails(self, valid_form_data):
        data = dict(valid_form_data)
        data["privacy"] = "True"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_uppercase_true_fails(self, valid_form_data):
        data = dict(valid_form_data)
        data["privacy"] = "TRUE"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_empty_string_fails(self, valid_form_data):
        data = dict(valid_form_data)
        data["privacy"] = ""
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_with_whitespace_fails(self, valid_form_data):
        data = dict(valid_form_data)
        data["privacy"] = " true "
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_numeric_string_fails(self, valid_form_data):
        data = dict(valid_form_data)
        data["privacy"] = "1"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_exact_true_passes(self, valid_form_data):
        data = dict(valid_form_data)
        data["privacy"] = "true"
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data


class TestValidateContactFormMultipleErrors:
    def test_multiple_missing_fields(self):
        data = {"first_name": "", "privacy": "true"}
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
        }

    def test_invalid_email_and_privacy(self):
        data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "false"
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_all_fields_invalid(self):
        data = {
            "first_name": "",
            "last_name": "  ",
            "email": "bad-email",
            "subject": "",
            "message": "",
            "privacy": "no"
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_example_from_spec_missing_privacy_false(self):
        data = {"email": "notanemail", "privacy": "false"}
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"


class TestValidateContactFormEdgeCases:
    def test_unknown_fields_are_ignored_in_valid_form(self, valid_form_data):
        data = dict(valid_form_data)
        data["unexpected_field"] = "some_value"
        data["another_unknown"] = "12345"
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data

    def test_unknown_fields_ignored_in_invalid_form(self):
        data = {"privacy": "false", "random_key": "random_value"}
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert "random_key" not in errors

    def test_email_blank_does_not_get_format_error(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = ""
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert len(errors) == 1

    def test_result_is_dict_type_on_success(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)
        assert isinstance(result, dict)

    def test_result_is_dict_type_on_error(self):
        status, result = validate_contact_form({})
        assert isinstance(result, dict)

    def test_status_is_string_ok(self, valid_form_data):
        status, _ = validate_contact_form(valid_form_data)
        assert isinstance(status, str)
        assert status == "ok"

    def test_status_is_string_error(self):
        status, _ = validate_contact_form({})
        assert isinstance(status, str)
        assert status == "error"

    def test_all_error_values_are_strings(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        for value in errors.values():
            assert isinstance(value, str)

    def test_all_error_keys_are_strings(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        for key in errors.keys():
            assert isinstance(key, str)

    def test_only_expected_fields_can_appear_in_errors(self):
        data = {"unexpected": "value"}
        status, errors = validate_contact_form(data)
        assert status == "error"
        expected_keys = {"first_name", "last_name", "email", "subject", "message", "privacy"}
        assert set(errors.keys()).issubset(expected_keys)

    def test_tab_and_newline_whitespace_in_message(self, valid_form_data):
        data = dict(valid_form_data)
        data["message"] = "\t\n  "
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_privacy_none_like_string_fails(self, valid_form_data):
        data = dict(valid_form_data)
        data["privacy"] = "None"
        status, err