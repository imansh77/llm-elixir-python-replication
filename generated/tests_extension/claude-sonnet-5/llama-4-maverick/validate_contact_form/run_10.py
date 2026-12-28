import pytest
from implementation import validate_contact_form


@pytest.fixture
def valid_form_data():
    """A fixture providing a fully valid contact form dictionary."""
    return {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "true"
    }


class TestValidateContactFormSuccess:
    """Tests for successful validation scenarios."""

    def test_valid_form_returns_ok(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result == valid_form_data

    def test_valid_form_returns_same_input_unmodified(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result is valid_form_data

    def test_valid_form_with_extra_unknown_fields_ignored(self, valid_form_data):
        data = dict(valid_form_data)
        data["extra_field"] = "some value"
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data

    def test_valid_form_with_whitespace_padded_values_still_valid(self):
        data = {
            "first_name": "  Anna  ",
            "last_name": " Muster ",
            "email": " anna@example.com ",
            "subject": " Kontakt ",
            "message": " Ich habe eine Frage. ",
            "privacy": "true"
        }
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data

    def test_valid_form_from_specification_example(self):
        data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data


class TestValidateContactFormMissingFields:
    """Tests for missing required fields."""

    def test_completely_empty_dict_returns_all_errors(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib deine E-Mail-Adresse ein",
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
        assert errors == {"email": "Bitte gib deine E-Mail-Adresse ein"}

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
    """Tests for blank (empty string) or whitespace-only fields."""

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

    def test_blank_last_name(self, valid_form_data):
        data = dict(valid_form_data)
        data["last_name"] = ""
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_whitespace_only_last_name(self, valid_form_data):
        data = dict(valid_form_data)
        data["last_name"] = "\t\n "
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_blank_email(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = ""
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"email": "Bitte gib deine E-Mail-Adresse ein"}

    def test_whitespace_only_email(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "   "
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"email": "Bitte gib deine E-Mail-Adresse ein"}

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

    def test_whitespace_only_message(self, valid_form_data):
        data = dict(valid_form_data)
        data["message"] = "  \n  "
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}


class TestValidateContactFormEmailValidation:
    """Tests for email format validation."""

    def test_invalid_email_missing_at_symbol(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "notanemail"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_missing_domain(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "john@"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_missing_dot_in_domain(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "john@examplecom"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_with_spaces(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "john doe@example.com"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_missing_local_part(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "@example.com"
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_double_at(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "john@@example.com"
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

    def test_empty_email_only_shows_blank_error_not_format_error(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = ""
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"email": "Bitte gib deine E-Mail-Adresse ein"}
        assert "Bitte gib eine gültige E-Mail-Adresse ein" not in errors.values()

    def test_email_with_surrounding_whitespace_valid(self, valid_form_data):
        data = dict(valid_form_data)
        data["email"] = "  john@example.com  "
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data


class TestValidateContactFormPrivacyValidation:
    """Tests for privacy field exact-match validation."""

    def test_privacy_false_string_fails(self, valid_form_data):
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

    def test_privacy_with_extra_whitespace_fails(self, valid_form_data):
        data = dict(valid_form_data)
        data["privacy"] = " true "
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_empty_string_fails(self, valid_form_data):
        data = dict(valid_form_data)
        data["privacy"] = ""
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
    """Tests for scenarios with multiple simultaneous validation failures."""

    def test_multiple_missing_fields_all_reported(self):
        data = {"first_name": "", "privacy": "true"}
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib deine E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "first_name": "Bitte gib deinen Vornamen ein"
        }

    def test_invalid_email_and_invalid_privacy_reported_together(self):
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

    def test_all_fields_blank_and_privacy_invalid(self):
        data = {
            "first_name": "",
            "last_name": "",
            "email": "",
            "subject": "",
            "message": "",
            "privacy": "false"
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib deine E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_example_from_specification_missing_privacy_and_first_name(self):
        data = {"first_name": "", "privacy": "true"}
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert "first_name" in errors
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert "privacy" not in errors

    def test_example_from_specification_invalid_email_and_false_privacy(self):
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
    """Tests ensuring unknown/extra fields don't affect validation."""

    def test_unknown_field_present_with_valid_data_still_ok(self, valid_form_data):
        data = dict(valid_form_data)
        data["phone_number"] = "123456789"
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data

    def test_unknown_field_does_not_generate_error(self):
        data = {"random_key": "random_value"}
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert "random_key" not in errors


class TestValidateContactFormReturnTypes:
    """Tests validating the structure and types of return values."""

    def test_success_returns_tuple_of_length_two(self, valid_form_data):
        result = validate_contact_form(valid_form_data)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_returns_tuple_of_length_two(self):
        result = validate_contact_form({})
        assert isinstance(result, tuple)
        assert len(result) == 2

    def