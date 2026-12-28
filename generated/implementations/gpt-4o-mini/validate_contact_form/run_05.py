import re
from typing import Dict, Tuple

def validate_contact_form(form_data: Dict[str, str]) -> Tuple[str, Dict[str, str] | Dict[str, str]]:
    error_map = {}
    
    # Required fields
    required_fields = {
        'first_name': 'Bitte gib deinen Vornamen ein',
        'last_name': 'Bitte gib deinen Nachnamen ein',
        'email': 'Bitte gib eine gültige E-Mail-Adresse ein',
        'subject': 'Bitte gib einen Betreff ein',
        'message': 'Bitte gib eine Nachricht ein',
        'privacy': 'Bitte bestätige die Datenschutzrichtlinie'
    }
    
    # Validate required fields
    for field, error_message in required_fields.items():
        value = form_data.get(field, '').strip()
        if not value:
            error_map[field] = error_message
    
    # Validate email format
    email = form_data.get('email', '').strip()
    if email and not re.match(r'^[^\s@]+@[^\s@]+\.[^\s@]+$', email):
        error_map['email'] = 'Bitte gib eine gültige E-Mail-Adresse ein'
    
    # Validate privacy agreement
    privacy = form_data.get('privacy', '').strip()
    if privacy != 'true':
        error_map['privacy'] = 'Bitte bestätige die Datenschutzrichtlinie'
    
    if error_map:
        return 'error', error_map
    
    return 'ok', form_data