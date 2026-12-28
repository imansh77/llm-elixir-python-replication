import re
from typing import Optional, Tuple, Dict, List


def validate_password(password: Optional[str]) -> Tuple[str, Dict[str, List[str]]]:
    """
    Validates the strength of a password based on specified requirements.

    Args:
        password: The password string to validate.

    Returns:
        A tuple with status ("ok" or "error") and either the validated password
        or a dictionary of error messages.
    """
    error_list: List[str] = []

    if password is None:
        error_list.append("can't be blank")
    else:
        if len(password) < 12:
            error_list.append("should be at least 12 character(s)")
        if len(password) > 72:
            error_list.append("should be at most 72 character(s)")
        
        if not re.search(r'[a-z]', password):
            error_list.append("at least one lower case character")
        if not re.search(r'[A-Z]', password):
            error_list.append("at least one upper case character")
        if not re.search(r'[!?@#$%^&*_0-9]', password):
            error_list.append("at least one digit or punctuation character")

    if not error_list:
        return ("ok", {"password": password})
    else:
        return ("error", {"password": error_list})