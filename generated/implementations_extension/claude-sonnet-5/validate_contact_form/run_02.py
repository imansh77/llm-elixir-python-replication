"""Module for validating contact form input."""

import re

EMAIL_REGEX = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")

_REQUIRED_FIELD_ERRORS = {
    "first_name": "Bitte gib deinen Vornamen ein",
    "last_name": "Bitte gib deinen Nachnamen ein",
    "email": "Bitte gib deine E-Mail-Adresse ein",
    "subject": "Bitte gib einen Betreff ein",
    "message": "Bitte gib eine Nachricht ein",
}

_EMAIL_INVALID_ERROR = "Bitte gib eine gültige E-Mail-Adresse ein"
_PRIVACY_ERROR = "Bitte bestätige die Datenschutzrichtlinie"


def validate_contact_form(form_data: dict) -> tuple[str, dict]:
    """Validate contact form input.

    Args:
        form_data: Dict with string keys and string values representing
            the submitted contact form fields.

    Returns:
        A tuple of ("ok", form_data) if all validations pass, or
        ("error", error_map) with field-specific German error messages
        if any validation fails.
    """
    errors: dict[str, str] = {}

    for field, error_message in _REQUIRED_FIELD_ERRORS.items():
        value = form_data.get(field, "")
        if not isinstance(value, str) or not value.strip():
            errors[field] = error_message
        elif field == "email" and not EMAIL_REGEX.match(value.strip()):
            errors[field] = _EMAIL_INVALID_ERROR

    if form_data.get("privacy") != "true":
        errors["privacy"] = _PRIVACY_ERROR

    if errors:
        return ("error", errors)

    return ("ok", form_data)