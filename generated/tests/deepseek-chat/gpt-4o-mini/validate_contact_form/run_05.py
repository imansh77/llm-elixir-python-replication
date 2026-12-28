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

def test_valid_form_returns_ok_with_input_data(valid_form_data):
    result = validate_contact_form(valid_form_data)
    assert result[0] == "ok"
    assert result[1] == valid_form_data

def test_missing_fields_return_all_required_errors():
    result = validate_contact_form({"privacy": "true"})
    assert result[0] == "error"
    assert set(result[1].keys()) == {
        "first_name", "last_name", "email", "subject", "message"
    }

def test_blank_fields_return_error_messages():
    result = validate_contact_form({
        "first_name": "   ",
        "last_name": "",
        "email": "   ",
        "subject": "",
        "message": "   ",
        "privacy": "true"
    })
    assert result[0] == "error"
    for field in ["first_name", "last_name", "email", "subject", "message"]:
        assert field in result[1]

def test_invalid_email_format():
    result = validate_contact_form({
        "first_name": "Test",
        "last_name": "User",
        "email": "notanemail",
        "subject": "Test",
        "message": "Test",
        "privacy": "true"
    })
    assert result[0] == "error"
    assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

@pytest.mark.parametrize("privacy_value", [
    "false", "True", "1", "", None
])
def test_invalid_privacy_values(valid_form_data, privacy_value):
    test_data = valid_form_data.copy()
    test_data["privacy"] = privacy_value
    result = validate_contact_form(test_data)
    assert result[0] == "error"
    assert result[1]["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

def test_email_validation_skipped_if_empty():
    result = validate_contact_form({
        "email": "",
        "privacy": "true"  # Other required fields missing too
    })
    assert result[0] == "error"
    # Should show empty message, not invalid format message
    assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

def test_multiple_errors_returned_simultaneously():
    result = validate_contact_form({
        "first_name": "   ",
        "email": "badformat",
        "privacy": "false"
    })
    assert result[0] == "error"
    assert len(result[1]) >= 3
    assert "first_name" in result[1]
    assert "email" in result[1]
    assert "privacy" in result[1]

def test_extra_fields_are_ignored(valid_form_data):
    test_data = valid_form_data.copy()
    test_data["extra_field"] = "should be ignored"
    result = validate_contact_form(test_data)
    assert result[0] == "ok"
    assert "extra_field" not in result[1]