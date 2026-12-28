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
        # Act
        result, data = validate_contact_form(valid_form_data)
        # Assert
        assert result == "ok"
        assert data == valid_form_data

    @pytest.mark.parametrize(
        "missing_field,expected_error",
        [
            ("first_name", "Bitte gib deinen Vornamen ein"),
            ("last_name", "Bitte gib deinen Nachnamen ein"),
            ("email", "Bitte gib deine E-Mail-Adresse ein"),
            ("subject", "Bitte gib einen Betreff ein"),
            ("message", "Bitte gib eine Nachricht ein"),
        ]
    )
    def test_missing_required_fields(self, valid_form_data, missing_field, expected_error):
        # Arrange
        form = valid_form_data.copy()
        form.pop(missing_field)
        # Act
        result, errors = validate_contact_form(form)
        # Assert
        assert result == "error"
        assert errors[missing_field] == expected_error
        # Only the missing field should be in errors if all others are valid
        assert len(errors) == 1

    @pytest.mark.parametrize(
        "field,expected_error",
        [
            ("first_name", "Bitte gib deinen Vornamen ein"),
            ("last_name", "Bitte gib deinen Nachnamen ein"),
            ("email", "Bitte gib deine E-Mail-Adresse ein"),
            ("subject", "Bitte gib einen Betreff ein"),
            ("message", "Bitte gib eine Nachricht ein"),
        ]
    )
    def test_blank_required_fields(self, valid_form_data, field, expected_error):
        # Arrange
        form = valid_form_data.copy()
        form[field] = "   "
        # Act
        result, errors = validate_contact_form(form)
        # Assert
        assert result == "error"
        assert errors[field] == expected_error
        assert len(errors) == 1

    def test_all_required_fields_missing(self):
        # Arrange
        form = {"privacy": "true"}
        # Act
        result, errors = validate_contact_form(form)
        # Assert
        assert result == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib deine E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
        }

    def test_email_invalid_format(self, valid_form_data):
        # Arrange
        form = valid_form_data.copy()
        form["email"] = "notanemail"
        # Act
        result, errors = validate_contact_form(form)
        # Assert
        assert result == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    @pytest.mark.parametrize("invalid_email", [
        "foo@", "@bar.com", "foo@bar", "foo bar@baz.com", "foo@bar..com", "foo@.com", "foo@bar.c", "foo@bar,com"
    ])
    def test_various_invalid_emails(self, valid_form_data, invalid_email):
        # Arrange
        form = valid_form_data.copy()
        form["email"] = invalid_email
        # Act
        result, errors = validate_contact_form(form)
        # Assert
        assert result == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_blank_only_triggers_blank_error(self, valid_form_data):
        # Arrange
        form = valid_form_data.copy()
        form["email"] = "   "
        # Act
        result, errors = validate_contact_form(form)
        # Assert
        assert result == "error"
        # Only the blank error, not the invalid format error
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"

    @pytest.mark.parametrize("privacy_value", [
        "", "false", "False", "TRUE", "True", "1", "yes", None, "tru", " true", "true ", "TRUE "
    ])
    def test_privacy_invalid_values(self, valid_form_data, privacy_value):
        # Arrange
        form = valid_form_data.copy()
        form["privacy"] = privacy_value
        # Act
        result, errors = validate_contact_form(form)
        # Assert
        assert result == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_missing(self, valid_form_data):
        # Arrange
        form = valid_form_data.copy()
        form.pop("privacy")
        # Act
        result, errors = validate_contact_form(form)
        # Assert
        assert result == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_multiple_errors_returned(self, valid_form_data):
        # Arrange
        form = valid_form_data.copy()
        form["first_name"] = ""
        form["email"] = "notanemail"
        form["privacy"] = "false"
        # Act
        result, errors = validate_contact_form(form)
        # Assert
        assert result == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert len(errors) == 3

    def test_unknown_fields_are_ignored(self, valid_form_data):
        # Arrange
        form = valid_form_data.copy()
        form["unexpected"] = "should be ignored"
        # Act
        result, data = validate_contact_form(form)
        # Assert
        assert result == "ok"
        assert data == form

    def test_fields_with_non_string_values_are_treated_as_blank(self, valid_form_data):
        # Arrange
        form = valid_form_data.copy()
        form["first_name"] = None
        form["last_name"] = 123
        form["email"] = []
        form["subject"] = {}
        form["message"] = False
        # Act
        result, errors = validate_contact_form(form)
        # Assert
        assert result == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert len(errors) == 5

    def test_returns_exact_input_dict_on_success(self, valid_form_data):
        # Arrange
        form = valid_form_data.copy()
        # Act
        result, data = validate_contact_form(form)
        # Assert
        assert result == "ok"
        assert data is form or data == form  # Accepts either same or equal dict

    def test_whitespace_trimmed_for_required_fields(self, valid_form_data):
        # Arrange
        form = {
            "first_name": "  Anna  ",
            "last_name": "\tMuster\n",
            "email": "  anna@example.com ",
            "subject": " Kontakt ",
            "message": "  Ich habe eine Frage. ",
            "privacy": "true"
        }
        # Act
        result, data = validate_contact_form(form)
        # Assert
        assert result == "ok"
        assert data == form