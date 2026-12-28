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

    @pytest.mark.parametrize(
        "missing_field,expected_error",
        [
            ("first_name", "Bitte gib deinen Vornamen ein"),
            ("last_name", "Bitte gib deinen Nachnamen ein"),
            ("email", "Bitte gib eine gültige E-Mail-Adresse ein"),
            ("subject", "Bitte gib einen Betreff ein"),
            ("message", "Bitte gib eine Nachricht ein"),
            ("privacy", "Bitte bestätige die Datenschutzrichtlinie"),
        ]
    )
    def test_missing_fields_return_field_specific_error(self, valid_form_data, missing_field, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data.pop(missing_field)
        # Act
        status, error_map = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert error_map[missing_field] == expected_error
        assert len(error_map) == 1

    @pytest.mark.parametrize(
        "field,blank_value,expected_error",
        [
            ("first_name", "   ", "Bitte gib deinen Vornamen ein"),
            ("last_name", "\t", "Bitte gib deinen Nachnamen ein"),
            ("email", " ", "Bitte gib eine gültige E-Mail-Adresse ein"),
            ("subject", "\n", "Bitte gib einen Betreff ein"),
            ("message", "", "Bitte gib eine Nachricht ein"),
            ("privacy", "   ", "Bitte bestätige die Datenschutzrichtlinie"),
        ]
    )
    def test_blank_fields_return_field_specific_error(self, valid_form_data, field, blank_value, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data[field] = blank_value
        # Act
        status, error_map = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert error_map[field] == expected_error
        assert len(error_map) == 1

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
            "foo@bar..com",
            "foo@bar.c",
            "@bar.com",
            "foo@.com",
            "foo@bar .com",
        ]
    )
    def test_invalid_email_format(self, valid_form_data, email_value):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = email_value
        # Act
        status, error_map = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert len(error_map) == 1

    @pytest.mark.parametrize(
        "privacy_value",
        [
            "false",
            "False",
            "TRUE",
            "True",
            "yes",
            "1",
            "0",
            "accepted",
            "tru",  # almost "true"
            "TRUE ",
            " true",
        ]
    )
    def test_invalid_privacy_value(self, valid_form_data, privacy_value):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["privacy"] = privacy_value
        # Act
        status, error_map = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert len(error_map) == 1

    def test_multiple_invalid_fields_all_errors_returned(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["first_name"] = " "
        input_data["email"] = "notanemail"
        input_data["privacy"] = "false"
        # Act
        status, error_map = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert error_map["first_name"] == "Bitte gib deinen Vornamen ein"
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        # Email is not blank, so should get format error
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert len(error_map) == 3

    def test_email_blank_only_shows_blank_error(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "   "
        # Act
        status, error_map = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        # Should only show blank error, not format error
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert len(error_map) == 1

    def test_unknown_fields_are_ignored(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["foo"] = "bar"
        input_data["another"] = "field"
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result == ("ok", input_data)

    def test_returns_original_input_dict_on_success(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        # Act
        status, returned_data = validate_contact_form(input_data)
        # Assert
        assert status == "ok"
        assert returned_data is input_data  # Should be the exact same object

    def test_whitespace_trimmed_for_validation(self, valid_form_data):
        # Arrange
        input_data = {
            "first_name": " Anna ",
            "last_name": " Muster ",
            "email": " anna@example.com ",
            "subject": " Kontakt ",
            "message": " Ich habe eine Frage. ",
            "privacy": " true "
        }
        # Act
        status, error_map = validate_contact_form(input_data)
        # Assert
        # privacy will fail because " true " != "true" after strip, so should pass
        assert status == "ok"

    def test_privacy_must_be_exactly_true(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["privacy"] = "True"
        # Act
        status, error_map = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert len(error_map) == 1

    def test_all_fields_missing_returns_all_errors(self):
        # Arrange
        input_data = {}
        # Act
        status, error_map = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert error_map == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }