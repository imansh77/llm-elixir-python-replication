# test_validate_contact_form.py

import pytest
from implementation import validate_contact_form

@pytest.fixture
def valid_form_data():
    return {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }

class TestValidateContactForm:
    def test_valid_input_returns_ok_and_original_data(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result == ("ok", input_data)

    @pytest.mark.parametrize("missing_field", [
        "first_name", "last_name", "email", "subject", "message", "privacy"
    ])
    def test_missing_required_fields(self, valid_form_data, missing_field):
        # Arrange
        input_data = valid_form_data.copy()
        input_data.pop(missing_field)
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert missing_field in errors
        if missing_field == "privacy":
            assert errors[missing_field] == "Bitte gib deinen privacy ein"
        else:
            assert errors[missing_field] == f"Bitte gib deinen {missing_field.replace('_', ' ')} ein"

    @pytest.mark.parametrize("field", [
        "first_name", "last_name", "email", "subject", "message"
    ])
    @pytest.mark.parametrize("value", ["", "   "])
    def test_blank_fields_are_invalid(self, valid_form_data, field, value):
        # Arrange
        input_data = valid_form_data.copy()
        input_data[field] = value
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert field in errors
        assert errors[field] == f"Bitte gib deinen {field.replace('_', ' ')} ein"

    @pytest.mark.parametrize("email", [
        "notanemail",
        "foo@bar",
        "foo@bar.",
        "foo@.com",
        "foo@bar,com",
        "foo bar@baz.com",
        "foo@bar@baz.com",
        "foo@bar..com",
        "@bar.com",
        "foo@.com",
        "foo@bar.c",
        "foo@bar.123",
        "foo@bar. com",
        "foo@ bar.com",
        "foo@bar .com",
        "foo@bar.com ",
        " foo@bar.com"
    ])
    def test_invalid_email_format(self, valid_form_data, email):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = email
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert "email" in errors
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_blank_only_triggers_blank_error(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "   "
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert "email" in errors
        assert errors["email"] == "Bitte gib deinen email ein"

    @pytest.mark.parametrize("privacy_value", [
        "", "   ", "True", "TRUE", "false", "False", "1", "yes", "on", "tru", "TRUE ", " true"
    ])
    def test_privacy_must_be_exactly_true(self, valid_form_data, privacy_value):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["privacy"] = privacy_value
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert "privacy" in errors
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_multiple_errors_returned(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["first_name"] = ""
        input_data["email"] = "notanemail"
        input_data["privacy"] = "false"
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert "first_name" in errors
        assert errors["first_name"] == "Bitte gib deinen first name ein"
        assert "email" in errors
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert "privacy" in errors
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_unknown_fields_are_ignored(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["unexpected"] = "should be ignored"
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result == ("ok", input_data)

    def test_returns_original_input_on_success(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        # Act
        status, returned_data = validate_contact_form(input_data)
        # Assert
        assert status == "ok"
        assert returned_data is input_data

    def test_missing_and_invalid_email_only_shows_blank_error(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "   "
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert "email" in errors
        assert errors["email"] == "Bitte gib deinen email ein"
        # Should not show the regex error

    def test_missing_and_invalid_privacy_only_shows_blank_error(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["privacy"] = "   "
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert "privacy" in errors
        # The error message for blank privacy is the same as for invalid privacy
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_all_fields_missing(self):
        # Arrange
        input_data = {}
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        for field in ["first_name", "last_name", "email", "subject", "message", "privacy"]:
            assert field in errors
            if field == "privacy":
                assert errors[field] == "Bitte gib deinen privacy ein"
            else:
                assert errors[field] == f"Bitte gib deinen {field.replace('_', ' ')} ein"