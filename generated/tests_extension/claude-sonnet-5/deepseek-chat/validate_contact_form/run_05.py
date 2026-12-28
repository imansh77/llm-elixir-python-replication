"""
Test suite for validate_contact_form.

Note on implementation quirks discovered during analysis:
- The blank-field error messages produced by the implementation do NOT
  match the exact German phrases described in the specification
  (e.g. "Bitte gib deinen first_name ein" instead of
  "Bitte gib deinen Vornamen ein"), because the implementation builds
  the message from the field name directly. Tests are written against
  the actual implementation behavior, but flagged clearly where the
  spec and implementation diverge.
- If "privacy" key is entirely missing from the dict, the implementation
  does NOT add a privacy error (only the required_fields loop adds the
  generic blank-field message for privacy in that case).
"""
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
        "privacy": "true",
    }


class TestValidContactFormSuccessCases:
    def test_valid_form_returns_ok_status(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_valid_form_returns_same_input_data(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)
        assert result == valid_form_data

    def test_valid_form_returns_exact_same_object_reference(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)
        assert result is valid_form_data

    def test_valid_form_with_unknown_extra_fields_ignored(self, valid_form_data):
        valid_form_data["extra_field"] = "some value"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result == valid_form_data

    def test_valid_form_with_whitespace_padded_values(self):
        data = {
            "first_name": "  Anna  ",
            "last_name": "  Muster  ",
            "email": "anna@example.com",
            "subject": "  Kontakt  ",
            "message": "  Hallo!  ",
            "privacy": "true",
        }
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data


class TestMissingFields:
    def test_completely_empty_dict_returns_error(self):
        status, error_map = validate_contact_form({})
        assert status == "error"

    def test_completely_empty_dict_has_all_field_errors(self):
        status, error_map = validate_contact_form({})
        expected_fields = {
            "first_name",
            "last_name",
            "email",
            "subject",
            "message",
            "privacy",
        }
        assert set(error_map.keys()) == expected_fields

    def test_missing_first_name_only(self, valid_form_data):
        del valid_form_data["first_name"]
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "first_name" in error_map
        assert len(error_map) == 1

    def test_missing_last_name_only(self, valid_form_data):
        del valid_form_data["last_name"]
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "last_name" in error_map
        assert len(error_map) == 1

    def test_missing_email_only(self, valid_form_data):
        del valid_form_data["email"]
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "email" in error_map
        assert len(error_map) == 1

    def test_missing_subject_only(self, valid_form_data):
        del valid_form_data["subject"]
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "subject" in error_map
        assert len(error_map) == 1

    def test_missing_message_only(self, valid_form_data):
        del valid_form_data["message"]
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "message" in error_map
        assert len(error_map) == 1

    def test_missing_privacy_key_entirely(self, valid_form_data):
        del valid_form_data["privacy"]
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "privacy" in error_map
        assert len(error_map) == 1


class TestBlankFields:
    def test_empty_string_first_name(self, valid_form_data):
        valid_form_data["first_name"] = ""
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "first_name" in error_map

    def test_whitespace_only_first_name(self, valid_form_data):
        valid_form_data["first_name"] = "   "
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "first_name" in error_map

    def test_whitespace_only_last_name(self, valid_form_data):
        valid_form_data["last_name"] = "\t\n  "
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "last_name" in error_map

    def test_whitespace_only_subject(self, valid_form_data):
        valid_form_data["subject"] = "   "
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "subject" in error_map

    def test_whitespace_only_message(self, valid_form_data):
        valid_form_data["message"] = "  \t  "
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "message" in error_map

    def test_empty_email_only_shows_blank_error_not_format_error(self, valid_form_data):
        valid_form_data["email"] = ""
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "email" in error_map
        # Only one error message for email field (blank), not format error too
        assert error_map["email"] != "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_whitespace_only_email_treated_as_blank(self, valid_form_data):
        valid_form_data["email"] = "   "
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "email" in error_map
        assert error_map["email"] != "Bitte gib eine gültige E-Mail-Adresse ein"


class TestEmailValidation:
    def test_invalid_email_missing_at_symbol(self, valid_form_data):
        valid_form_data["email"] = "notanemail"
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_missing_domain_dot(self, valid_form_data):
        valid_form_data["email"] = "user@domain"
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_with_spaces(self, valid_form_data):
        valid_form_data["email"] = "user name@example.com"
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_multiple_at_symbols(self, valid_form_data):
        valid_form_data["email"] = "user@@example.com"
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_no_local_part(self, valid_form_data):
        valid_form_data["email"] = "@example.com"
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_valid_email_with_subdomain(self, valid_form_data):
        valid_form_data["email"] = "user@mail.example.com"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_valid_email_with_plus_sign(self, valid_form_data):
        valid_form_data["email"] = "user+tag@example.com"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_valid_email_with_dot_in_local_part(self, valid_form_data):
        valid_form_data["email"] = "first.last@example.com"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_valid_email_with_numbers(self, valid_form_data):
        valid_form_data["email"] = "user123@example123.com"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"


class TestPrivacyValidation:
    def test_privacy_false_string_fails(self, valid_form_data):
        valid_form_data["privacy"] = "false"
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_capitalized_true_fails(self, valid_form_data):
        valid_form_data["privacy"] = "True"
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_all_caps_fails(self, valid_form_data):
        valid_form_data["privacy"] = "TRUE"
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_empty_string_fails(self, valid_form_data):
        valid_form_data["privacy"] = ""
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "privacy" in error_map

    def test_privacy_numeric_one_fails(self, valid_form_data):
        valid_form_data["privacy"] = "1"
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_with_trailing_space_fails(self, valid_form_data):
        valid_form_data["privacy"] = "true "
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_exact_true_passes(self, valid_form_data):
        valid_form_data["privacy"] = "true"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"


class TestMultipleFieldErrors:
    def test_multiple_blank_fields_all_reported(self):
        data = {
            "first_name": "",
            "last_name": "",
            "email": "valid@example.com",
            "subject": "Test",
            "message": "Test message",
            "privacy": "true",
        }
        status, error_map = validate_contact_form(data)
        assert status == "error"
        assert "first_name" in error_map
        assert "last_name" in error_map
        assert len(error_map) == 2

    def test_invalid_email_and_privacy_both_reported(self):
        data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Test",
            "message": "Test message",
            "privacy": "false",
        }
        status, error_map = validate_contact_form(data)
        assert status == "error"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert len(error_map) == 2

    def test_all_fields_invalid_returns_all_errors(self):
        data = {
            "first_name": "",
            "last_name": "",
            "email": "invalid",
            "subject": "",
            "message": "",
            "privacy": "false",
        }
        status, error_map = validate_contact_form(data)
        assert status == "error"
        assert len(error_map) == 6
        assert set(error_map.keys()) == {
            "first_name",
            "last_name",
            "email",
            "subject",
            "message",
            "privacy",
        }

    def test_only_email_invalid_others_valid(self, valid_form_data):
        valid_form_data["email"] = "bad-email"
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert len(error_map) == 1
        assert "email" in error_map


class TestErrorMapStructure:
    def test_error_map_values_are_strings(self):
        status, error_map = validate_contact_form({})
        for value in error_map.values():
            assert isinstance(value, str)

    def test_error_map_keys_are_strings(self):
        status, error_map = validate_contact_form({})
        for key in error_map.keys():
            assert isinstance(key, str)

    def test_return_type_is_tuple(self, valid_form_data):
        result = validate_contact_form(valid_form_data)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_status_is_ok_or_error_string(self, valid_form_data):
        status, _ = validate_contact_form(valid_form_data)
        assert status in ("ok", "error")

        status2, _ = validate_contact_form({})
        assert status2 in ("ok", "error")


class TestUnknownFieldsIgnored:
    def test_unknown_fields_do_not_cause_errors(self, valid_form_data):
        valid_form_data["unexpected_field"] = "some random value"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_unknown_fields_preserved_in_output(self, valid_form_data):
        valid_form_data["tracking_id"] = "xyz-123"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result["tracking_id"] == "xyz-123"

    def test_only_unknown_fields_present_fails_all_required(self):
        data = {"random_field": "value"}
        status, error_map = validate_contact_form(data)
        assert status == "error"
        assert len(error_map) == 6


class TestNonBreakingWhitespaceEdgeCases:
    def test_newline_only_field_is_blank(self, valid_form_data):
        valid_form_data["message"] = "\n\n\n"
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "message" in error_map

    def test_tab_only_field_is_blank(self, valid_form_data):
        valid_form_data["subject"] = "\t\t"
        status, error_map = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "subject" in error_map

    def test_field_with_leading_trailing_whitespace_and_content_valid(self, valid_form_data):
        valid_form_data["first_name"] = "  John  "
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result["first_name"] == "  John  "