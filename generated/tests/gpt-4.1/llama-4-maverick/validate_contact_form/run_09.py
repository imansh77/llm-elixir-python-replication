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
            ("privacy", "Bitte bestätige die Datenschutzrichtlinie"),
        ]
    )
    def test_missing_fields_return_error(self, valid_form_data, missing_field, expected_error):
        # Arrange
        form_data = valid_form_data.copy()
        form_data.pop(missing_field)
        # Act
        result, errors = validate_contact_form(form_data)
        # Assert
        assert result == "error"
        assert errors[missing_field] == expected_error
        assert len(errors) == 1

    @pytest.mark.parametrize(
        "field,blank_value,expected_error",
        [
            ("first_name", "   ", "Bitte gib deinen Vornamen ein"),
            ("last_name", "\t", "Bitte gib deinen Nachnamen ein"),
            ("email", " ", "Bitte gib deine E-Mail-Adresse ein"),
            ("subject", "\n", "Bitte gib einen Betreff ein"),
            ("message", "   ", "Bitte gib eine Nachricht ein"),
            ("privacy", " ", "Bitte bestätige die Datenschutzrichtlinie"),
        ]
    )
    def test_blank_fields_return_error(self, valid_form_data, field, blank_value, expected_error):
        # Arrange
        form_data = valid_form_data.copy()
        form_data[field] = blank_value
        # Act
        result, errors = validate_contact_form(form_data)
        # Assert
        assert result == "error"
        assert errors[field] == expected_error
        assert len(errors) == 1

    @pytest.mark.parametrize(
        "email_value",
        [
            "notanemail",
            "foo@bar",
            "foo@bar.",
            "foo@.com",
            "foo@bar,com",
            "foo bar@baz.com",
            "foo@bar@baz.com",
            "@baz.com",
            "foo@baz",
            "foo@baz.c",
            "foo@baz..com",
            "foo@baz .com",
        ]
    )
    def test_invalid_email_format(self, valid_form_data, email_value):
        # Arrange
        form_data = valid_form_data.copy()
        form_data["email"] = email_value
        # Act
        result, errors = validate_contact_form(form_data)
        # Assert
        assert result == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_blank_only_triggers_blank_error(self, valid_form_data):
        # Arrange
        form_data = valid_form_data.copy()
        form_data["email"] = "   "
        # Act
        result, errors = validate_contact_form(form_data)
        # Assert
        assert result == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert len(errors) == 1

    @pytest.mark.parametrize(
        "privacy_value",
        [
            "True",
            "TRUE",
            "false",
            "False",
            "1",
            "yes",
            "",
            "   ",
            None,
        ]
    )
    def test_privacy_must_be_exact_true(self, valid_form_data, privacy_value):
        # Arrange
        form_data = valid_form_data.copy()
        if privacy_value is None:
            form_data.pop("privacy")
        else:
            form_data["privacy"] = privacy_value
        # Act
        result, errors = validate_contact_form(form_data)
        # Assert
        assert result == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_multiple_errors_returned(self, valid_form_data):
        # Arrange
        form_data = valid_form_data.copy()
        form_data["first_name"] = " "
        form_data["email"] = "notanemail"
        form_data["privacy"] = "false"
        # Act
        result, errors = validate_contact_form(form_data)
        # Assert
        assert result == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        # Email should only show format error if not blank
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert len(errors) == 3

    def test_all_fields_missing_returns_all_errors(self):
        # Arrange
        form_data = {}
        # Act
        result, errors = validate_contact_form(form_data)
        # Assert
        assert result == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib deine E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_unknown_fields_are_ignored(self, valid_form_data):
        # Arrange
        form_data = valid_form_data.copy()
        form_data["unexpected"] = "foobar"
        # Act
        result, data = validate_contact_form(form_data)
        # Assert
        assert result == "ok"
        assert data == form_data

    def test_input_dict_is_not_modified(self, valid_form_data):
        # Arrange
        original = valid_form_data.copy()
        # Act
        _, data = validate_contact_form(valid_form_data)
        # Assert
        assert valid_form_data == original
        assert data == original

    def test_email_with_leading_and_trailing_spaces_is_invalid(self, valid_form_data):
        # Arrange
        form_data = valid_form_data.copy()
        form_data["email"] = "  anna@example.com  "
        # Act
        result, errors = validate_contact_form(form_data)
        # Assert
        assert result == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_fields_with_leading_and_trailing_spaces_are_trimmed_for_blankness(self, valid_form_data):
        # Arrange
        form_data = valid_form_data.copy()
        form_data["first_name"] = "   "
        # Act
        result, errors = validate_contact_form(form_data)
        # Assert
        assert result == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"