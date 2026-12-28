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

    def test_valid_form_with_extra_unknown_fields_ignored(self, valid_form_data):
        valid_form_data["extra_field"] = "ignored"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result == valid_form_data

    def test_valid_form_with_whitespace_around_values(self):
        data = {
            "first_name": "  John  ",
            "last_name": "  Doe  ",
            "email": "john@example.com",
            "subject": "  Frage  ",
            "message": "  Hallo!  ",
            "privacy": "true"
        }
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data


class TestValidateContactFormMissingFields:
    def test_missing_first_name(self, valid_form_data):
        del valid_form_data["first_name"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_missing_last_name(self, valid_form_data):
        del valid_form_data["last_name"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_missing_email(self, valid_form_data):
        del valid_form_data["email"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_missing_subject(self, valid_form_data):
        del valid_form_data["subject"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_missing_message(self, valid_form_data):
        del valid_form_data["message"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_missing_privacy(self, valid_form_data):
        del valid_form_data["privacy"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_completely_empty_dict(self):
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


class TestValidateContactFormBlankFields:
    def test_blank_first_name(self, valid_form_data):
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

    def test_whitespace_only_subject(self, valid_form_data):
        valid_form_data["subject"] = "  \t "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_whitespace_only_message(self, valid_form_data):
        valid_form_data["message"] = "\n\n"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_blank_email_shows_blank_error_not_format_error(self, valid_form_data):
        valid_form_data["email"] = "   "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}


class TestValidateContactFormEmailFormat:
    @pytest.mark.parametrize("invalid_email", [
        "notanemail",
        "missing_at_sign.com",
        "missing_domain@",
        "@missingusername.com",
        "no_dot@domain",
        "spaces in@email.com",
        "trailing@dot.",
        "double@@at.com",
        "user@domain@com",
    ])
    def test_invalid_email_format(self, valid_form_data, invalid_email):
        valid_form_data["email"] = invalid_email
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    @pytest.mark.parametrize("valid_email", [
        "john@example.com",
        "jane.doe@sub.example.co.uk",
        "user+tag@example.org",
        "a@b.co",
        "user_name@domain.io",
    ])
    def test_valid_email_format(self, valid_form_data, valid_email):
        valid_form_data["email"] = valid_email
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result["email"] == valid_email


class TestValidateContactFormPrivacy:
    @pytest.mark.parametrize("invalid_privacy", [
        "True",
        "TRUE",
        "false",
        "1",
        "yes",
        "",
        " true",
        "true ",
        "trueee",
    ])
    def test_invalid_privacy_values(self, valid_form_data, invalid_privacy):
        valid_form_data["privacy"] = invalid_privacy
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_exactly_true_passes(self, valid_form_data):
        valid_form_data["privacy"] = "true"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result == valid_form_data


class TestValidateContactFormMultipleErrors:
    def test_multiple_fields_invalid_returns_all_errors(self):
        data = {
            "first_name": "",
            "last_name": "",
            "email": "notanemail",
            "subject": "",
            "message": "",
            "privacy": "false"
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

    def test_partial_errors_first_name_and_privacy(self):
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

    def test_email_and_privacy_errors_from_spec_example(self):
        data = {"email": "notanemail", "privacy": "false"}
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert "first_name" in errors
        assert "last_name" in errors
        assert "subject" in errors
        assert "message" in errors


class TestValidateContactFormUnknownFields:
    def test_unknown_fields_do_not_cause_errors(self, valid_form_data):
        valid_form_data["phone_number"] = "12345"
        valid_form_data["favorite_color"] = "blue"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result == valid_form_data

    def test_unknown_fields_present_with_invalid_known_fields(self):
        data = {
            "first_name": "",
            "unexpected_key": "value",
            "privacy": "true"
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert "unexpected_key" not in errors
        assert "first_name" in errors


class TestValidateContactFormReturnTypes:
    def test_success_returns_tuple_of_length_two(self, valid_form_data):
        result = validate_contact_form(valid_form_data)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_returns_tuple_of_length_two(self):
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

    def test_error_map_is_dict_with_string_values(self):
        _, errors = validate_contact_form({})
        assert isinstance(errors, dict)
        for key, value in errors.items():
            assert isinstance(key, str)
            assert isinstance(value, str)


class TestValidateContactFormDoesNotMutateInput:
    def test_input_dict_not_mutated_on_success(self, valid_form_data):
        original_copy = dict(valid_form_data)
        validate_contact_form(valid_form_data)
        assert valid_form_data == original_copy

    def test_input_dict_not_mutated_on_error(self):
        data = {"first_name": "", "privacy": "false"}
        original_copy = dict(data)
        validate_contact_form(data)
        assert data == original_copy