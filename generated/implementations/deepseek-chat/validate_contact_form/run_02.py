import re
from typing import Dict, Tuple, Union

def validate_contact_form(form_data: Dict[str, str]) -> Tuple[str, Union[Dict[str, str], Dict[str, Dict[str, str]]]]:
    error_map = {}
    required_fields = [
        'first_name',
        'last_name',
        'email',
        'subject',
        'message',
        'privacy'
    ]
    
    # Check for missing or blank required fields
    for field in required_fields:
        value = form_data.get(field, '').strip()
        if not value:
            if field == 'first_name':
                error_map[field] = 'Bitte gib deinen Vornamen ein'
            elif field == 'last_name':
                error_map[field] = 'Bitte gib deinen Nachnamen ein'
            elif field == 'email':
                error_map[field] = 'Bitte gib eine gültige E-Mail-Adresse ein'
            elif field == 'subject':
                error_map[field] = 'Bitte gib einen Betreff ein'
            elif field == 'message':
                error_map[field] = 'Bitte gib eine Nachricht ein'
            elif field == 'privacy':
                error_map[field] = 'Bitte bestätige die Datenschutzrichtlinie'
    
    # Validate email format if not blank
    email = form_data.get('email', '').strip()
    if email and 'email' not in error_map:
        if not re.match(r'^[^\s@]+@[^\s@]+\.[^\s@]+$', email):
            error_map['email'] = 'Bitte gib eine gültige E-Mail-Adresse ein'
    
    # Validate privacy if not blank
    privacy = form_data.get('privacy', '').strip()
    if privacy and 'privacy' not in error_map:
        if privacy.lower() != 'true':
            error_map['privacy'] = 'Bitte bestätige die Datenschutzrichtlinie'
    
    if error_map:
        return ('error', error_map)
    else:
        return ('ok', form_data)