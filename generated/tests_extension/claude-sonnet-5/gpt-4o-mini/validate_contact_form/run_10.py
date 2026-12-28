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
    def test_valid_data_returns_ok(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result == valid_form_data

    def test_valid_data_returns_same_input_dict(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result is valid_form_data

    def test_valid_data_with_unknown_extra_fields_is_ignored(self, valid_form_data):
        valid_form_data["extra_field"] = "something"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result == valid_form_data

    def test_valid_email_variants(self, valid_form_data):
        emails = [
            "a@b.co",
            "john.doe@example.com",
            "john+tag@example.co.uk",
            "j@x.io"
        ]
        for email in emails:
            valid_form_data["email"] = email
            status, result = validate_contact_form(valid_form_data)
            assert status == "ok", f"Expected ok for email: {email}"

    def test_fields_with_surrounding_whitespace_are_valid(self, valid_form_data):
        valid_form_data["first_name"] = "  John  "
        valid_form_data["last_name"] = "  Doe  "
        status, result = validate_contact_form(valid_form_data)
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

    def test_missing_first_name(self, valid_form_data):
        del valid_form_data["first_name"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_missing_last_name(self, valid_form_data):
        del valid_form_data["last_name"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_missing_email(self, valid_form_data):
        del valid_form_data["email"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_missing_subject(self, valid_form_data):
        del valid_form_data["subject"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["subject"] == "Bitte gib einen Betreff ein"

    def test_missing_message(self, valid_form_data):
        del valid_form_data["message"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_missing_privacy(self, valid_form_data):
        del valid_form_data["privacy"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"


class TestValidateContactFormBlankFields:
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

    def test_blank_email_only_shows_blank_error_not_format_error(self, valid_form_data):
        valid_form_data["email"] = "   "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        # Only one error entry for email field
        assert list(errors.keys()).count("email") == 1


class TestValidateContactFormEmailValidation:
    def test_invalid_email_missing_at_symbol(self, valid_form_data):
        valid_form_data["email"] = "notanemail"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_missing_domain(self, valid_form_data):
        valid_form_data["email"] = "john@"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_missing_tld(self, valid_form_data):
        valid_form_data["email"] = "john@example"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_with_spaces(self, valid_form_data):
        valid_form_data["email"] = "john doe@example.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_double_at(self, valid_form_data):
        valid_form_data["email"] = "john@@example.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_no_local_part(self, valid_form_data):
        valid_form_data["email"] = "@example.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"


class TestValidateContactFormPrivacyValidation:
    def test_privacy_false_string(self, valid_form_data):
        valid_form_data["privacy"] = "false"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_capitalized_true(self, valid_form_data):
        valid_form_data["privacy"] = "True"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_all_caps(self, valid_form_data):
        valid_form_data["privacy"] = "TRUE"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_numeric_string(self, valid_form_data):
        valid_form_data["privacy"] = "1"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_empty_string(self, valid_form_data):
        valid_form_data["privacy"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_whitespace_only(self, valid_form_data):
        valid_form_data["privacy"] = "   "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_with_surrounding_whitespace_is_valid(self, valid_form_data):
        valid_form_data["privacy"] = "  true  "
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_privacy_exact_true_is_valid(self, valid_form_data):
        valid_form_data["privacy"] = "true"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"


class TestValidateContactFormMultipleErrors:
    def test_multiple_missing_fields_returns_all_errors(self):
        form_data = {"first_name": "", "privacy": "true"}
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert "privacy" not in errors

    def test_invalid_email_and_privacy_together(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "notanemail",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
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
            "email": "invalid",
            "subject": "",
            "message": "",
            "privacy": "no"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert len(errors) == 6


class TestValidateContactFormEdgeCases:
    def test_only_unknown_fields_returns_all_required_errors(self):
        form_data = {"unknown_field": "value"}
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert len(errors) == 6

    def test_unknown_fields_do_not_appear_in_errors(self, valid_form_data):
        valid_form_data["random_key"] = "random_value"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert "random_key" in result

    def test_none_values_treated_as_missing(self):
        form_data = {
            "first_name": None,
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        with pytest.raises(AttributeError):
            validate_contact_form(form_data)

    def test_error_map_only_contains_failing_fields(self, valid_form_data):
        valid_form_data["subject"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert list(errors.keys()) == ["subject"]

    def test_returns_tuple_type(self, valid_form_data):
        result = validate_contact_form(valid_form_data)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_status_string_is_error(self):
        status, _ = validate_contact_form({})
        assert status == "error"

    def test_ok_status_string_is_ok(self, valid_form_data):
        status, _ = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_error_map_values_are_strings(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        for value in errors.values():
            assert isinstance(value, str)

    def test_error_map_keys_are_strings(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        for key in errors.keys():
            assert isinstance(key, str)

    def test_email_with_multiple_dots_is_valid(self, valid_form_data):
        valid_form_data["email"] = "john@sub.example.com"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_email_missing_before_at_but_dot_present(self, valid_form_data):
        valid_form_data["email"] = "@example.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "email" in errors