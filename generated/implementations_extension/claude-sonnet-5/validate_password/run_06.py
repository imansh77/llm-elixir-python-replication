"""Password validation module.

Provides a function to validate the strength and presence of a user's
password, enforcing length and complexity requirements.
"""

import re


def validate_password(password: str | None) -> tuple[str, dict]:
    """Validate a password's presence, length, and complexity.

    Args:
        password: The password value to validate. May be None.

    Returns:
        A tuple of ("ok", {"password": password}) if the password is valid,
        or ("error", error_map) where error_map maps field names to lists
        of error messages.
    """
    errors: list[str] = []

    if password is None or password == "":
        errors.append("can't be blank")
        return "error", {"password": errors}

    if not isinstance(password, str):
        errors.append("can't be blank")
        return "error", {"password": errors}

    if len(password) < 12 or len(password) > 72:
        errors.append("should be at least 12 character(s)")

    if not re.search(r'[a-z]', password):
        errors.append("at least one lower case character")

    if not re.search(r'[A-Z]', password):
        errors.append("at least one upper case character")

    if not re.search(r'[!?@#$%^&*_0-9]', password):
        errors.append("at least one digit or punctuation character")

    if errors:
        return "error", {"password": errors}

    return "ok", {"password": password}