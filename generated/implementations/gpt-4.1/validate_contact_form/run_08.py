import re
from typing import Dict, Tuple, Any

def validate_contact_form(
    form_data: Dict[str, str]
) -> Tuple[str, Dict[str, str] | Dict[str, str]]:
    """
    Validates contact form input for required fields, correct formatting,
    and agreement to privacy.

    Returns:
        ("ok", input_data) if valid,
        ("error", error_map) otherwise.
    """
    required_fields = {
        'first_name': 'Bitte gib deinen Vornamen ein',
        'last_name': 'Bitte gib deinen Nachnamen ein',
        'email': 'Bitte gib eine gültige E-Mail-Adresse ein',
        'subject': 'Bitte gib einen Betreff ein',
        'message': 'Bitte gib eine Nachricht ein',
        'privacy': 'Bitte bestätige die Datenschutzrichtlinie'
    }

    error_map: Dict[str, str] = {}

    # Validate non-privacy fields for presence and non-empty (after strip)
    for field in ('first_name', 'last_name', 'email', 'subject', 'message'):
        value = form_data.get(field, '')
        if not value or not value.strip():
            error_map[field] = required_fields[field]

    # Email format validation (only if not empty and not already errored)
    email = form_data.get('email', '')
    if 'email' not in error_map and email:
        email_regex = r'^[^\s@]+@[^\s@]+\.[^\s@]+$'
        if not re.match(email_regex, email):
            error_map['email'] = required_fields['email']

    # Privacy validation: must be exactly "true"
    privacy = form_data.get('privacy', '')
    if privacy != 'true':
        error_map['privacy'] = required_fields['privacy']

    if error_map:
        return ('error', error_map)
    return ('ok', form_data)