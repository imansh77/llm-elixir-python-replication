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
        elif field == 'email' and value and not re.match(r'^[^\s@]+@[^\s@]+\.[^\s@]+$', value):
            error_map[field] = error_message
    
    # Validate privacy
    if form_data.get('privacy') != 'true':
        error_map['privacy'] = required_fields['privacy']
    
    if error_map:
        return 'error', error_map
    
    return 'ok', form_data