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

    def test_valid_form_returns_same_dict_instance_unmodified(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result is valid_form_data

    def test_valid_form_with_unicode_characters(self):
        data = {
            "first_name": "Jörg",
            "last_name": "Müller",
            "email": "joerg.mueller@example.de",
            "subject": "Frage über Produkt",
            "message": "Hätte gerne mehr Infos.",
            "privacy": "true"
        }
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data

    def test_valid_form_ignores_unknown_fields(self, valid_form_data):
        data = dict(valid_form_data)
        data["extra_field"] = "should be ignored"
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data

    def test_valid_email_with_subdomain(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "user@mail.example.co.uk"
        status, result = validate_contact_form(data)
        assert status == "ok"

    def test_valid_email_with_plus_sign(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "user+tag@example.com"
        status, result = validate_contact_form(data)
        assert status == "ok"

    def test_fields_with_leading_trailing_whitespace_but_content(self, valid_form_data):
        data = dict(valid_form_data)
        data["first_name"] = "  John  "
        status, result = validate_contact_form(data)
        assert status == "ok"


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
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_whitespace_only_first_name(self, valid_form_data):
        data = dict(valid_form_data)
        data["first_name"] = "   "
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_whitespace_only_last_name(self, valid_form_data):
        data = dict(valid_form_data)
        data["last_name"] = "\t\n"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_whitespace_only_subject(self, valid_form_data):
        data = dict(valid_form_data)
        data["subject"] = "    "
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["subject"] == "Bitte gib einen Betreff ein"

    def test_whitespace_only_message(self, valid_form_data):
        data = dict(valid_form_data)
        data["message"] = "  \n  "
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_blank_email_shows_blank_error_not_format_error(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = ""
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_whitespace_only_email_shows_blank_error(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "   "
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"


class TestValidateContactFormEmailFormat:
    def test_invalid_email_missing_at_symbol(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "notanemail"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_missing_domain_dot(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "user@example"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_missing_local_part(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "@example.com"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_with_spaces(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "user name@example.com"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_multiple_at_symbols(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "user@@example.com"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_no_tld(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "user@example."
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"


class TestValidateContactFormPrivacy:
    def test_privacy_false_string(self, valid_form_data):
        data = dict(valid_form_data)
        data["privacy"] = "false"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_capitalized_true(self, valid_form_data):
        data = dict(valid_form_data)
        data["privacy"] = "True"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_all_caps_true(self, valid_form_data):
        data = dict(valid_form_data)
        data["privacy"] = "TRUE"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_empty_string(self, valid_form_data):
        data = dict(valid_form_data)
        data["privacy"] = ""
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_with_whitespace_around_true(self, valid_form_data):
        data = dict(valid_form_data)
        data["privacy"] = " true "
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_numeric_one(self, valid_form_data):
        data = dict(valid_form_data)
        data["privacy"] = "1"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}


class TestValidateContactFormMultipleErrors:
    def test_multiple_blank_fields(self):
        data = {"first_name": "", "privacy": "true"}
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert "privacy" not in errors

    def test_invalid_email_and_privacy(self):
        data = {"email": "notanemail", "privacy": "false"}
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_all_fields_invalid(self):
        data = {
            "first_name": "  ",
            "last_name": "",
            "email": "bad-email",
            "subject": "",
            "message": "   ",
            "privacy": "no"
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert len(errors) == 6

    def test_only_email_and_privacy_invalid(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "invalid"
        data["privacy"] = "false"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }


class TestValidateContactFormEdgeCases:
    def test_extra_unknown_fields_do_not_cause_errors(self, valid_form_data):
        data = dict(valid_form_data)
        data["phone"] = "1234567890"
        data["unexpected"] = "value"
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data

    def test_error_map_only_contains_actual_errors(self, valid_form_data):
        data = dict(valid_form_data)
        data["subject"] = ""
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}
        assert "first_name" not in errors
        assert "last_name" not in errors
        assert "email" not in errors
        assert "message" not in errors
        assert "privacy" not in errors

    def test_all_fields_valid_except_privacy_missing_key(self, valid_form_data):
        data = dict(valid_form_data)
        del data["privacy"]
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_return_type_is_tuple(self, valid_form_data):
        result = validate_contact_form(valid_form_data)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_status_string(self):
        status, _ = validate_contact_form({})
        assert status == "error"
        assert isinstance(status, str)

    def test_ok_status_string(self, valid_form_data):
        status, _ = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert isinstance(status, str)

    def test_error_map_is_dict_with_string_values(self):
        _, errors = validate_contact_form({})
        assert isinstance(errors, dict)
        for key, value in errors.items():
            assert isinstance(key, str)
            assert isinstance(value, str)

    def test_email_with_multiple_dots_in_domain(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "user@mail.sub.example.com"
        status, result = validate_contact_form(data)
        assert status == "ok"

    def test_first_name_with_only_tabs_and_newlines(self, valid_form_data):
        data = dict(valid_form_data)
        data["first_name"] = "\t\n\r "
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_message_with_valid_content_and_special_characters(self, valid_form_data):
        data = dict(valid_form_data)
        data["message"] = "Hallo! Wie geht's dir? 100% gut :)"
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data