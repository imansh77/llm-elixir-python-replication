import pytest
from implementation import validate_contact_form


VALID_FORM = {
    "first_name": "Anna",
    "last_name": "Muster",
    "email": "anna@example.com",
    "subject": "Kontakt",
    "message": "Ich habe eine Frage.",
    "privacy": "true"
}


@pytest.fixture
def valid_form_data():
    """Returns a fresh copy of a fully valid form."""
    return dict(VALID_FORM)


class TestValidContactForm:
    """Tests for the happy path scenarios."""

    def test_valid_form_returns_ok(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result == valid_form_data

    def test_valid_form_returns_same_dict_object(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result is valid_form_data

    def test_valid_form_with_whitespace_padded_values(self):
        form_data = {
            "first_name": "  Anna  ",
            "last_name": "  Muster  ",
            "email": "anna@example.com",
            "subject": "  Kontakt  ",
            "message": "  Ich habe eine Frage.  ",
            "privacy": "true"
        }

        status, result = validate_contact_form(form_data)

        assert status == "ok"
        assert result == form_data

    def test_valid_form_with_extra_unknown_fields_ignored(self, valid_form_data):
        valid_form_data["extra_field"] = "should be ignored"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result == valid_form_data

    @pytest.mark.parametrize("email", [
        "john@example.com",
        "john.doe@example.co.uk",
        "j@e.co",
        "john+tag@example.com",
        "john_doe@sub.example.com",
    ])
    def test_valid_email_formats(self, valid_form_data, email):
        valid_form_data["email"] = email

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result["email"] == email


class TestMissingFields:
    """Tests for missing individual fields."""

    def test_empty_dict_returns_all_errors(self):
        status, errors = validate_contact_form({})

        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert "email" in errors

    def test_missing_first_name_only(self, valid_form_data):
        del valid_form_data["first_name"]

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_missing_last_name_only(self, valid_form_data):
        del valid_form_data["last_name"]

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_missing_subject_only(self, valid_form_data):
        del valid_form_data["subject"]

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_missing_message_only(self, valid_form_data):
        del valid_form_data["message"]

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_missing_email_only(self, valid_form_data):
        del valid_form_data["email"]

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert "email" in errors

    def test_missing_privacy_only(self, valid_form_data):
        del valid_form_data["privacy"]

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}


class TestBlankFields:
    """Tests for fields present but blank or whitespace-only."""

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

    def test_blank_last_name(self, valid_form_data):
        valid_form_data["last_name"] = ""

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_whitespace_only_last_name(self, valid_form_data):
        valid_form_data["last_name"] = "\t\n  "

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_blank_subject(self, valid_form_data):
        valid_form_data["subject"] = ""

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_whitespace_only_subject(self, valid_form_data):
        valid_form_data["subject"] = "    "

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_blank_message(self, valid_form_data):
        valid_form_data["message"] = ""

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_whitespace_only_message(self, valid_form_data):
        valid_form_data["message"] = "   \n  "

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_blank_email_shows_blank_error_not_regex_error(self, valid_form_data):
        valid_form_data["email"] = ""

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert "email" in errors
        # Per spec: blank email shows blank-specific message, not regex failure message
        assert errors["email"] != "Bitte gib eine gültige E-Mail-Adresse ein" or \
               errors["email"] == "Bitte gib deine E-Mail-Adresse ein"

    def test_whitespace_only_email(self, valid_form_data):
        valid_form_data["email"] = "   "

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert "email" in errors


class TestEmailValidation:
    """Tests specifically for email format validation."""

    @pytest.mark.parametrize("invalid_email", [
        "notanemail",
        "missing_at_sign.com",
        "@missinguser.com",
        "user@",
        "user@domain",
        "user domain@example.com",
        "user@ example.com",
        "user@example .com",
    ])
    def test_invalid_email_formats_return_error(self, valid_form_data, invalid_email):
        valid_form_data["email"] = invalid_email

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_with_spaces_is_invalid(self, valid_form_data):
        valid_form_data["email"] = "john doe@example.com"

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_without_domain_dot_is_invalid(self, valid_form_data):
        valid_form_data["email"] = "john@examplecom"

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_with_multiple_at_signs_is_invalid(self, valid_form_data):
        valid_form_data["email"] = "john@doe@example.com"

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"


class TestPrivacyValidation:
    """Tests for the privacy agreement field."""

    def test_privacy_false_string_fails(self, valid_form_data):
        valid_form_data["privacy"] = "false"

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_capitalized_true_fails(self, valid_form_data):
        valid_form_data["privacy"] = "True"

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_all_caps_true_fails(self, valid_form_data):
        valid_form_data["privacy"] = "TRUE"

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_empty_string_fails(self, valid_form_data):
        valid_form_data["privacy"] = ""

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_with_whitespace_fails(self, valid_form_data):
        valid_form_data["privacy"] = " true "

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_numeric_one_fails(self, valid_form_data):
        valid_form_data["privacy"] = "1"

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_exact_true_passes(self, valid_form_data):
        valid_form_data["privacy"] = "true"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"


class TestMultipleErrors:
    """Tests for scenarios with multiple invalid fields at once."""

    def test_multiple_missing_fields_all_reported(self):
        form_data = {"first_name": "", "privacy": "true"}

        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert "email" in errors
        assert "privacy" not in errors  # privacy is valid here

    def test_invalid_email_and_privacy_together(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Test",
            "message": "Test message",
            "privacy": "false"
        }

        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors == {
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_all_fields_invalid(self):
        form_data = {
            "first_name": "",
            "last_name": "   ",
            "email": "bad-email",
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


class TestOutputStructure:
    """Tests verifying the overall shape/type of return values."""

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

    def test_error_status_is_error_string(self):
        status, _ = validate_contact_form({})

        assert status == "error"

    def test_error_map_values_are_strings(self):
        _, errors = validate_contact_form({})

        for value in errors.values():
            assert isinstance(value, str)

    def test_error_map_keys_are_strings(self):
        _, errors = validate_contact_form({})

        for key in errors.keys():
            assert isinstance(key, str)

    def test_input_data_not_mutated_on_success(self, valid_form_data):
        original_copy = dict(valid_form_data)

        validate_contact_form(valid_form_data)

        assert valid_form_data == original_copy

    def test_input_data_not_mutated_on_error(self):
        form_data = {"first_name": ""}
        original_copy = dict(form_data)

        validate_contact_form(form_data)

        assert form_data == original_copy


class TestUnknownFields:
    """Tests to ensure unknown fields don't interfere with validation."""

    def test_unknown_field_does_not_cause_error(self, valid_form_data):
        valid_form_data["phone_number"] = "12345"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result["phone_number"] == "12345"

    def test_unknown_field_present_in_error_case_but_ignored(self):
        form_data = {"first_name": "", "unexpected_key": "value"}

        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert "unexpected_key" not in errors


class TestNonStringWhitespaceVariants:
    """Tests for various whitespace characters that should count as blank."""

    @pytest.mark.parametrize("whitespace_value", [
        " ",
        "\t",
        "\n",
        "\r",
        "  \t\n  ",
    ])
    def test_various_whitespace_only_first_names_fail(self, valid_form_data, whitespace_value):
        valid_form_data["first_name"] = whitespace_value

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"