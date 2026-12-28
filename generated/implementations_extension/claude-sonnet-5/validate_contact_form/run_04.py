"""Contact form validation module.

Provides backend-safe validation for contact form input, checking required
fields, email format, and privacy policy agreement.
"""
import re

EMAIL_REGEX = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")

REQUIRED_FIELD_MESSAGES = {
    "first_name": "Bitte gib deinen Vornamen ein",
    "last_name": "Bitte gib deinen Nachnamen ein",
    "email": "Bitte gib deine E-Mail-Adresse ein",
    "subject": "Bitte gib einen Betreff ein",
    "message": "Bitte gib eine Nachricht ein",
}

EMAIL_INVALID_MESSAGE = "Bitte gib eine gültige E-Mail-Adresse ein"
PRIVACY_ERROR_MESSAGE = "Bitte bestätige die Datenschutzrichtlinie"


def validate_contact_form(form_data: dict[str, str]) -> tuple[str, dict[str, str]]:
    """Validates contact form input data.

    Args:
        form_data: Dictionary containing form fields as strings.

    Returns:
        A tuple ("ok", form_data) if validation succeeds, or
        ("error", error_map) if validation fails, where error_map contains
        field names mapped to German error messages.
    """
    errors: dict[str, str] = {}

    for field, message in REQUIRED_FIELD_MESSAGES.items():
        value = form_data.get(field, "")
        if not isinstance(value, str) or not value.strip():
            errors[field] = message

    email_value = form_data.get("email", "")
    if isinstance(email_value, str) and email_value.strip():
        if not EMAIL_REGEX.match(email_value.strip()):
            errors["email"] = EMAIL_INVALID_MESSAGE

    privacy_value = form_data.get("privacy", "")
    if privacy_value != "true":
        errors["privacy"] = PRIVACY_ERROR_MESSAGE

    if errors:
        return ("error", errors)

    return ("ok", form_data)