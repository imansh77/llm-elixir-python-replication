"""Contact form validation module."""
import re

EMAIL_PATTERN = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")

_BLANK_MESSAGES = {
    "first_name": "Bitte gib deinen Vornamen ein",
    "last_name": "Bitte gib deinen Nachnamen ein",
    "email": "Bitte gib deine E-Mail-Adresse ein",
    "subject": "Bitte gib einen Betreff ein",
    "message": "Bitte gib eine Nachricht ein",
}

_EMAIL_INVALID_MESSAGE = "Bitte gib eine gültige E-Mail-Adresse ein"
_PRIVACY_MESSAGE = "Bitte bestätige die Datenschutzrichtlinie"


def validate_contact_form(form_data: dict) -> tuple[str, dict]:
    """Validate contact form input data.

    Args:
        form_data: dict containing form fields as strings.

    Returns:
        Tuple of ("ok", form_data) if valid, or ("error", error_map) if invalid.
    """
    errors: dict[str, str] = {}

    for field, message in _BLANK_MESSAGES.items():
        value = form_data.get(field, "")
        if not isinstance(value, str) or not value.strip():
            errors[field] = message
        elif field == "email" and not EMAIL_PATTERN.match(value.strip()):
            errors[field] = _EMAIL_INVALID_MESSAGE

    privacy_value = form_data.get("privacy", "")
    if privacy_value != "true":
        errors["privacy"] = _PRIVACY_MESSAGE

    if errors:
        return ("error", errors)

    return ("ok", form_data)