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
            # Use specific error messages for blank fields
            if field == 'email':
                error_map[field] = 'Bitte gib eine gültige E-Mail-Adresse ein'
            elif field == 'first_name':
                error_map[field] = 'Bitte gib deinen Vornamen ein'
            elif field == 'last_name':
                error_map[field] = 'Bitte gib deinen Nachnamen ein'
            elif field == 'subject':
                error_map[field] = 'Bitte gib einen Betreff ein'
            elif field == 'message':
                error_map[field] = 'Bitte gib eine Nachricht ein'

    # Email format validation (only if not already blank)
    email = form_data.get('email', '')
    if 'email' not in error_map and email:
        email_regex = r'^[^\s@]+@[^\s@]+\.[^\s@]+$'
        if not re.match(email_regex, email):
            error_map['email'] = 'Bitte gib eine gültige E-Mail-Adresse ein'

    # Privacy validation
    privacy = form_data.get('privacy', '')
    if privacy != 'true':
        error_map['privacy'] = 'Bitte bestätige die Datenschutzrichtlinie'

    if error_map:
        return ('error', error_map)
    return ('ok', form_data)