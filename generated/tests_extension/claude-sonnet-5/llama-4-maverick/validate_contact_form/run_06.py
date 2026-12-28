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


class TestValidContactForm:
    def test_all_valid_fields_returns_ok(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result == valid_form_data

    def test_valid_form_returns_same_dict_unmodified(self, valid_form_data):
        original = dict(valid_form_data)
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result is valid_form_data
        assert result == original

    def test_valid_form_with_extra_unknown_fields_ignored(self, valid_form_data):
        valid_form_data["extra_field"] = "should be ignored"
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result == valid_form_data

    def test_valid_email_formats(self, valid_form_data):
        valid_emails = [
            "user@example.com",
            "user.name@example.co.uk",
            "user+tag@example.com",
            "user_name@sub.example.com",
        ]
        for email in valid_emails:
            valid_form_data["email"] = email
            status, result = validate_contact_form(valid_form_data)
            assert status == "ok", f"Expected ok for email: {email}"


class TestMissingFields:
    def test_empty_dict_returns_all_errors(self):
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
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert "last_name" not in errors

    def test_missing_last_name_only(self, valid_form_data):
        del valid_form_data["last_name"]
        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_missing_email_only(self, valid_form_data):
        del valid_form_data["email"]
        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"

    def test_missing_subject_only(self, valid_form_data):
        del valid_form_data["subject"]
        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["subject"] == "Bitte gib einen Betreff ein"

    def test_missing_message_only(self, valid_form_data):
        del valid_form_data["message"]
        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_missing_privacy_only(self, valid_form_data):
        del valid_form_data["privacy"]
        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"


class TestBlankFields:
    def test_blank_first_name(self, valid_form_data):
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

    def test_blank_email(self, valid_form_data):
        valid_form_data["email"] = ""
        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"

    def test_whitespace_only_email(self, valid_form_data):
        valid_form_data["email"] = "   "
        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"

    def test_blank_subject(self, valid_form_data):
        valid_form_data["subject"] = ""
        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["subject"] == "Bitte gib einen Betreff ein"

    def test_blank_message(self, valid_form_data):
        valid_form_data["message"] = ""
        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_whitespace_only_message(self, valid_form_data):
        valid_form_data["message"] = "  \n\t "
        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_field_with_leading_trailing_whitespace_but_content_is_valid(self, valid_form_data):
        valid_form_data["first_name"] = "  John  "
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result["first_name"] == "  John  "


class TestEmailValidation:
    def test_invalid_email_missing_at_symbol(self, valid_form_data):
        valid_form_data["email"] = "notanemail"
        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_missing_domain(self, valid_form_data):
        valid_form_data["email"] = "user@"
        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_missing_dot(self, valid_form_data):
        valid_form_data["email"] = "user@example"
        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_missing_username(self, valid_form_data):
        valid_form_data["email"] = "@example.com"
        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_with_spaces(self, valid_form_data):
        valid_form_data["email"] = "user name@example.com"
        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_multiple_at_symbols(self, valid_form_data):
        valid_form_data["email"] = "user@@example.com"
        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_blank_email_shows_blank_message_not_format_message(self, valid_form_data):
        valid_form_data["email"] = ""
        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["email"] != "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_with_leading_trailing_whitespace_valid_after_trim(self, valid_form_data):
        valid_form_data["email"] = "  john@example.com  "
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"


class TestPrivacyValidation:
    def test_privacy_false_string(self, valid_form_data):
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

    def test_privacy_with_whitespace_fails(self, valid_form_data):
        valid_form_data["privacy"] = " true "
        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_empty_string_fails(self, valid_form_data):
        valid_form_data["privacy"] = ""
        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_exact_true_passes(self, valid_form_data):
        valid_form_data["privacy"] = "true"
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"

    def test_privacy_numeric_one_fails(self, valid_form_data):
        valid_form_data["privacy"] = "1"
        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"


class TestMultipleErrors:
    def test_multiple_missing_fields_returns_all_errors(self):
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
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "notanemail",
            "subject": "Kontakt",
            "message": "Hallo",
            "privacy": "false"
        }
        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert len(errors) == 2

    def test_all_fields_invalid(self):
        form_data = {
            "first_name": "",
            "last_name": "",
            "email": "invalid-email",
            "subject": "",
            "message": "",
            "privacy": "no"
        }
        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert len(errors) == 6
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_example_from_spec_first_name_empty(self):
        form_data = {"first_name": "", "privacy": "true"}
        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_example_from_spec_invalid_email_and_privacy_false(self):
        form_data = {"email": "notanemail", "privacy": "false"}
        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"


class TestReturnTypeAndStructure:
    def test_ok_status_returns_tuple(self, valid_form_data):
        result = validate_contact_form(valid_form_data)

        assert isinstance(result, tuple)
        assert len(result) == 2
        assert result[0] == "ok"

    def test_error_status_returns_tuple(self):
        result = validate_contact_form({})

        assert isinstance(result, tuple)
        assert len(result) == 2
        assert result[0] == "error"

    def test_error_map_is_dict(self):
        _, errors = validate_contact_form({})

        assert isinstance(errors, dict)

    def test_error_map_keys_are_strings(self):
        _, errors = validate_contact_form({})

        for key in errors:
            assert isinstance(key, str)

    def test_error_map_values_are_strings(self):
        _, errors = validate_contact_form({})

        for value in errors.values():
            assert isinstance(value, str)

    def test_ok_result_is_input_data(self, valid_form_data):
        _, result = validate_contact_form(valid_form_data)

        assert result == valid_form_data


class TestExampleFromSpecification:
    def test_full_valid_example(self):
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


class TestUnknownFields:
    def test_unknown_fields_do_not_cause_errors(self, valid_form_data):
        valid_form_data["unexpected_field"] = "some value"
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"

    def test_unknown_fields_not_in_error_map(self):
        form_data = {"unexpected_field": "value"}
        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert "unexpected_field" not in errors


class TestNonStringPrivacyEdgeCases:
    def test_privacy_none_value_fails(self, valid_form_data):
        valid_form_data["privacy"] = None
        with pytest.raises(AttributeError):
            validate_contact_form(valid_form_data)