"""Contact form validation utilities."""

import re

EMAIL_PATTERN = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")

_REQUIRED_FIELD_MESSAGES = {
    "first_name": "Bitte gib deinen Vornamen ein",
    "last_name": "Bitte gib deinen Nachnamen ein",
    "email": "Bitte gib deine E-Mail-Adresse ein",
    "subject": "Bitte gib einen Betreff ein",
    "message": "Bitte gib eine Nachricht ein",
}

_EMAIL_INVALID_MESSAGE = "Bitte gib eine gültige E-Mail-Adresse ein"
_PRIVACY_MESSAGE = "Bitte bestätige die Datenschutzrichtlinie"


def validate_contact_form(form_data: dict) -> tuple[str, dict]:
    """Validate contact form input.

    Args:
        form_data: dict with string keys and string values representing
            the submitted contact form fields.

    Returns:
        A tuple of ("ok", form_data) if all validations pass, or
        ("error", error_map) with field-specific German error messages
        if any validation fails.
    """
    errors: dict[str, str] = {}

    for field, message in _REQUIRED_FIELD_MESSAGES.items():
        value = form_data.get(field, "")
        if not isinstance(value, str) or not value.strip():
            errors[field] = message

    if "email" not in errors:
        email_value = form_data.get("email", "").strip()
        if not EMAIL_PATTERN.match(email_value):
            errors["email"] = _EMAIL_INVALID_MESSAGE

    if form_data.get("privacy") != "true":
        errors["privacy"] = _PRIVACY_MESSAGE

    if errors:
        return ("error", errors)

    return ("ok", form_data)