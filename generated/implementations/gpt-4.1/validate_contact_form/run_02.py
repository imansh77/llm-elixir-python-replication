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
    required_fields = [
        'first_name',
        'last_name',
        'email',
        'subject',
        'message',
        'privacy'
    ]

    error_messages = {
        'first_name': 'Bitte gib deinen Vornamen ein',
        'last_name': 'Bitte gib deinen Nachnamen ein',
        'email_blank': 'Bitte gib deine E-Mail-Adresse ein',
        'email_invalid': 'Bitte gib eine gültige E-Mail-Adresse ein',
        'subject': 'Bitte gib einen Betreff ein',
        'message': 'Bitte gib eine Nachricht ein',
        'privacy': 'Bitte bestätige die Datenschutzrichtlinie'
    }

    error_map: Dict[str, str] = {}

    # Validate first_name
    first_name = form_data.get('first_name', '')
    if not first_name.strip():
        error_map['first_name'] = error_messages['first_name']

    # Validate last_name
    last_name = form_data.get('last_name', '')
    if not last_name.strip():
        error_map['last_name'] = error_messages['last_name']

    # Validate email
    email = form_data.get('email', '')
    email_stripped = email.strip()
    if not email_stripped:
        error_map['email'] = error_messages['email_blank']
    else:
        email_regex = r'^[^\s@]+@[^\s@]+\.[^\s@]+$'
        if not re.match(email_regex, email_stripped):
            error_map['email'] = error_messages['email_invalid']

    # Validate subject
    subject = form_data.get('subject', '')
    if not subject.strip():
        error_map['subject'] = error_messages['subject']

    # Validate message
    message = form_data.get('message', '')
    if not message.strip():
        error_map['message'] = error_messages['message']

    # Validate privacy
    privacy = form_data.get('privacy', '')
    if privacy != 'true':
        error_map['privacy'] = error_messages['privacy']

    if error_map:
        return ('error', error_map)
    return ('ok', form_data)