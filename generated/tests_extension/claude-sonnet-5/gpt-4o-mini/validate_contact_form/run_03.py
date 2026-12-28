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

    def test_valid_form_returns_same_object_unmodified(self, valid_form_data):
        original = dict(valid_form_data)
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result is valid_form_data
        assert valid_form_data == original

    def test_valid_form_with_extra_unknown_fields_ignored(self, valid_form_data):
        valid_form_data["extra_field"] = "irrelevant"
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result == valid_form_data

    def test_valid_form_with_leading_trailing_whitespace_in_fields(self):
        form_data = {
            "first_name": "  John  ",
            "last_name": "  Doe  ",
            "email": "john@example.com",
            "subject": "  Frage  ",
            "message": "  Hallo!  ",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)

        assert status == "ok"
        assert result == form_data

    def test_valid_email_various_formats(self):
        emails = [
            "user@example.com",
            "user.name@example.co.uk",
            "user+tag@example.io",
            "u@e.co"
        ]
        for email in emails:
            form_data = {
                "first_name": "John",
                "last_name": "Doe",
                "email": email,
                "subject": "Subject",
                "message": "Message",
                "privacy": "true"
            }
            status, result = validate_contact_form(form_data)
            assert status == "ok", f"Failed for email: {email}"


class TestValidateContactFormMissingFields:
    def test_completely_empty_dict_returns_all_errors(self):
        status, error_map = validate_contact_form({})

        assert status == "error"
        assert error_map["first_name"] == "Bitte gib deinen Vornamen ein"
        assert error_map["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert error_map["subject"] == "Bitte gib einen Betreff ein"
        assert error_map["message"] == "Bitte gib eine Nachricht ein"
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_missing_first_name_only(self, valid_form_data):
        del valid_form_data["first_name"]
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_missing_last_name_only(self, valid_form_data):
        del valid_form_data["last_name"]
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_missing_email_only(self, valid_form_data):
        del valid_form_data["email"]
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_missing_subject_only(self, valid_form_data):
        del valid_form_data["subject"]
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"subject": "Bitte gib einen Betreff ein"}

    def test_missing_message_only(self, valid_form_data):
        del valid_form_data["message"]
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"message": "Bitte gib eine Nachricht ein"}

    def test_missing_privacy_only(self, valid_form_data):
        del valid_form_data["privacy"]
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}


class TestValidateContactFormBlankFields:
    def test_blank_first_name(self, valid_form_data):
        valid_form_data["first_name"] = ""
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_whitespace_only_first_name(self, valid_form_data):
        valid_form_data["first_name"] = "   "
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_whitespace_only_last_name(self, valid_form_data):
        valid_form_data["last_name"] = "\t\n"
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_whitespace_only_subject(self, valid_form_data):
        valid_form_data["subject"] = "    "
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"subject": "Bitte gib einen Betreff ein"}

    def test_whitespace_only_message(self, valid_form_data):
        valid_form_data["message"] = "  \t  "
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"message": "Bitte gib eine Nachricht ein"}

    def test_blank_email_shows_blank_error_not_regex_error(self, valid_form_data):
        valid_form_data["email"] = ""
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_whitespace_only_email_shows_blank_error(self, valid_form_data):
        valid_form_data["email"] = "   "
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}


class TestValidateContactFormEmailValidation:
    def test_invalid_email_missing_at_symbol(self, valid_form_data):
        valid_form_data["email"] = "notanemail"
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_missing_domain(self, valid_form_data):
        valid_form_data["email"] = "user@"
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_missing_local_part(self, valid_form_data):
        valid_form_data["email"] = "@example.com"
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_missing_tld(self, valid_form_data):
        valid_form_data["email"] = "user@example"
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_with_spaces(self, valid_form_data):
        valid_form_data["email"] = "user name@example.com"
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_multiple_at_symbols(self, valid_form_data):
        valid_form_data["email"] = "user@@example.com"
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_no_dot_after_at(self, valid_form_data):
        valid_form_data["email"] = "user@examplecom"
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}


class TestValidateContactFormPrivacyValidation:
    def test_privacy_false_string(self, valid_form_data):
        valid_form_data["privacy"] = "false"
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_capital_true(self, valid_form_data):
        valid_form_data["privacy"] = "True"
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_all_caps_true(self, valid_form_data):
        valid_form_data["privacy"] = "TRUE"
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_numeric_one(self, valid_form_data):
        valid_form_data["privacy"] = "1"
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_empty_string(self, valid_form_data):
        valid_form_data["privacy"] = ""
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_whitespace_around_true_is_stripped(self, valid_form_data):
        valid_form_data["privacy"] = "  true  "
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"

    def test_privacy_with_trailing_whitespace_only_true(self, valid_form_data):
        valid_form_data["privacy"] = "true "
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"


class TestValidateContactFormMultipleErrors:
    def test_multiple_missing_fields_returns_all_errors(self):
        form_data = {"first_name": "", "privacy": "true"}
        status, error_map = validate_contact_form(form_data)

        assert status == "error"
        assert error_map["first_name"] == "Bitte gib deinen Vornamen ein"
        assert error_map["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert error_map["subject"] == "Bitte gib einen Betreff ein"
        assert error_map["message"] == "Bitte gib eine Nachricht ein"
        assert "privacy" not in error_map

    def test_invalid_email_and_privacy_together(self):
        form_data = {"email": "notanemail", "privacy": "false"}
        status, error_map = validate_contact_form(form_data)

        assert status == "error"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert error_map["first_name"] == "Bitte gib deinen Vornamen ein"
        assert error_map["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert error_map["subject"] == "Bitte gib einen Betreff ein"
        assert error_map["message"] == "Bitte gib eine Nachricht ein"

    def test_all_fields_invalid(self):
        form_data = {
            "first_name": "   ",
            "last_name": "",
            "email": "bad-email",
            "subject": "",
            "message": "   ",
            "privacy": "no"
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


class TestValidateContactFormUnknownFields:
    def test_unknown_fields_do_not_cause_errors(self, valid_form_data):
        valid_form_data["unexpected_field"] = "some value"
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result == valid_form_data

    def test_unknown_fields_ignored_even_when_other_errors_exist(self):
        form_data = {
            "first_name": "",
            "unexpected_field": "some value",
            "privacy": "true"
        }
        status, error_map = validate_contact_form(form_data)

        assert status == "error"
        assert "unexpected_field" not in error_map
        assert error_map["first_name"] == "Bitte gib deinen Vornamen ein"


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

    def test_error_map_keys_are_strings(self):
        _, error_map = validate_contact_form({})
        for key in error_map.keys():
            assert isinstance(key, str)


class TestValidateContactFormEdgeCases:
    def test_email_with_valid_format_but_privacy_false(self, valid_form_data):
        valid_form_data["privacy"] = "false"
        status, error_map = validate_contact_form(valid_form_data)

        assert status == "error"
        assert error_map == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_only_privacy_field_present_and_true(self):
        form_data = {"privacy": "true"}
        status, error_map = validate_contact_form(form_data)

        assert status == "error"
        assert "privacy" not in error_map
        assert len(error_map) == 5

    def test_form_data_with_none_values_raises_or_handles_gracefully(self):
        form_data = {
            "first_name": None,
            "last_name": "Doe",
            "email": "test@example.com",
            "subject": "Subject",
            "message": "Message",
            "privacy": "true"
        }
        with pytest.raises(AttributeError):
            validate_contact_form(form_data)

    def test_email_exactly_at_minimum_valid_format(self, valid_form_data):
        valid_form_data["email"] = "a@b.c"
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"

    def test_long