from typing import Optional, Tuple, Dict, List, Any

def validate_password(
    password: Optional[str]
) -> Tuple[str, Dict[str, Any]]:
    """
    Validates the strength and presence of a user's password.

    Args:
        password (Optional[str]): The password value to validate.

    Returns:
        Tuple[str, Dict[str, Any]]: ("ok", {"password": password}) if valid,
        otherwise ("error", {"password": [error messages]}).
    """
    error_messages: List[str] = []

    if password is None or (isinstance(password, str) and password.strip() == ''):
        return ('error', {'password': ["can't be blank"]})

    if not isinstance(password, str):
        return ('error', {'password': ["can't be blank"]})

    length = len(password)
    if length < 12:
        error_messages.append('should be at least 12 character(s)')
    if length > 72:
        error_messages.append('should be at most 72 character(s)')

    if not any(c.islower() for c in password):
        error_messages.append('at least one lower case character')
    if not any(c.isupper() for c in password):
        error_messages.append('at least one upper case character')
    if not any(
        c.isdigit() or c in {'!', '?', '@', '#', '$', '%', '^', '&', '*', '_'}
        for c in password
    ):
        error_messages.append('at least one digit or punctuation character')

    if error_messages:
        return ('error', {'password': error_messages})

    return ('ok', {'password': password})