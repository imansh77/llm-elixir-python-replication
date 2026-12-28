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

    def test_valid_form_returns_same_dict_instance(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result is valid_form_data

    def test_valid_form_with_unicode_names(self):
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

    def test_valid_form_ignores_unknown_fields(self, valid_form_data):
        data = dict(valid_form_data)
        data["extra_field"] = "should be ignored"

        status, result = validate_contact_form(data)

        assert status == "ok"
        assert result == data

    def test_valid_email_with_subdomain(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "john@mail.example.com"

        status, result = validate_contact_form(data)

        assert status == "ok"

    def test_valid_email_with_plus_and_dots(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "john.doe+test@example.co.uk"

        status, result = validate_contact_form(data)

        assert status == "ok"

    def test_fields_with_surrounding_whitespace_are_valid(self, valid_form_data):
        data = dict(valid_form_data)
        data["first_name"] = "  John  "
        data["last_name"] = "  Doe  "

        status, result = validate_contact_form(data)

        assert status == "ok"


class TestValidateContactFormMissingFields:
    def test_empty_dict_returns_all_errors(self):
        status, errors = validate_contact_form({})

        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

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

    def test_whitespace_only_subject(self, valid_form_data):
        data = dict(valid_form_data)
        data["subject"] = "    "

        status, errors = validate_contact_form(data)

        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_whitespace_only_message(self, valid_form_data):
        data = dict(valid_form_data)
        data["message"] = "   \n\t  "

        status, errors = validate_contact_form(data)

        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_whitespace_only_email_treated_as_blank(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "   "

        status, errors = validate_contact_form(data)

        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}


class TestValidateContactFormEmailValidation:
    def test_invalid_email_no_at_sign(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "notanemail"

        status, errors = validate_contact_form(data)

        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_no_domain_dot(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "john@example"

        status, errors = validate_contact_form(data)

        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_no_local_part(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "@example.com"

        status, errors = validate_contact_form(data)

        assert status == "error"
        assert "email" in errors

    def test_invalid_email_with_spaces(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "john doe@example.com"

        status, errors = validate_contact_form(data)

        assert status == "error"
        assert "email" in errors

    def test_invalid_email_multiple_at_signs(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "john@@example.com"

        status, errors = validate_contact_form(data)

        assert status == "error"
        assert "email" in errors

    def test_invalid_email_missing_tld(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "john@example."

        status, errors = validate_contact_form(data)

        assert status == "error"
        assert "email" in errors

    def test_email_with_leading_trailing_whitespace_valid(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "  john@example.com  "

        status, result = validate_contact_form(data)

        assert status == "ok"


class TestValidateContactFormPrivacyValidation:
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

    def test_privacy_uppercase_true(self, valid_form_data):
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

    def test_privacy_numeric_string(self, valid_form_data):
        data = dict(valid_form_data)
        data["privacy"] = "1"

        status, errors = validate_contact_form(data)

        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_with_whitespace_around_true(self, valid_form_data):
        data = dict(valid_form_data)
        data["privacy"] = "  true  "

        status, result = validate_contact_form(data)

        assert status == "ok"

    def test_privacy_true_with_trailing_space_only_no_strip_mismatch(self, valid_form_data):
        data = dict(valid_form_data)
        data["privacy"] = "true "

        status, result = validate_contact_form(data)

        assert status == "ok"


class TestValidateContactFormMultipleErrors:
    def test_multiple_fields_invalid(self):
        data = {"first_name": "", "privacy": "true"}

        status, errors = validate_contact_form(data)

        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein"
        }

    def test_invalid_email_and_privacy(self):
        data = {"email": "notanemail", "privacy": "false"}

        status, errors = validate_contact_form(data)

        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert "first_name" in errors
        assert "last_name" in errors
        assert "subject" in errors
        assert "message" in errors

    def test_all_fields_present_but_invalid(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "bad-email"
        data["privacy"] = "no"
        data["first_name"] = "   "

        status, errors = validate_contact_form(data)

        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }


class TestValidateContactFormEdgeCases:
    def test_all_whitespace_values(self):
        data = {
            "first_name": " ",
            "last_name": " ",
            "email": " ",
            "subject": " ",
            "message": " ",
            "privacy": " "
        }

        status, errors = validate_contact_form(data)

        assert status == "error"
        assert len(errors) == 6

    def test_email_blank_does_not_trigger_regex_error_duplicate(self):
        data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }

        status, errors = validate_contact_form(data)

        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_returns_tuple_type(self, valid_form_data):
        result = validate_contact_form(valid_form_data)

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_status_returns_dict_type(self):
        status, errors = validate_contact_form({})

        assert isinstance(errors, dict)

    def test_unknown_fields_do_not_cause_errors(self, valid_form_data):
        data = dict(valid_form_data)
        data["phone"] = "123456789"
        data["random_key"] = "random_value"

        status, result = validate_contact_form(data)

        assert status == "ok"
        assert result == data

    def test_only_unknown_fields_provided(self):
        data = {"foo": "bar", "baz": "qux"}

        status, errors = validate_contact_form(data)

        assert status == "error"
        assert len(errors) == 6

    def test_privacy_none_like_string(self, valid_form_data):
        data = dict(valid_form_data)
        data["privacy"] = "None"

        status, errors = validate_contact_form(data)

        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_message_with_only_newlines(self, valid_form_data):
        data = dict(valid_form_data)
        data["message"] = "\n\n\n"

        status, errors = validate_contact_form(data)

        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_valid_data_with_extra_whitespace_in_message(self, valid_form_data):
        data = dict(valid_form_data)
        data["message"] = "  This is a valid message.  "

        status, result = validate_contact_form(data)

        assert status == "ok"

    def test_long_valid_input(self, valid_form_data):
        data = dict(valid_form_data)
        data["message"] = "A" * 5000

        status, result = validate_contact_form(data)

        assert status == "ok"

    def test_special_characters_in_names(self, valid_form_data):
        data = dict(valid_form_data)
        data["first_name"] = "Jean-Luc"
        data["last_name"] = "O'Brien"

        status, result = validate_contact_form(data)

        assert status == "ok"