"""Password validation module.

Validates the strength and presence of a user's password according to
security rules enforced before account creation or update.
"""

import re


def validate_password(password: str | None) -> tuple[str, dict[str, object]]:
    """Validate a password's presence, length, and complexity.

    Args:
        password: The password value to validate. May be None.

    Returns:
        A tuple of ("ok", {"password": password}) if validation succeeds,
        or ("error", {"password": [error messages]}) if validation fails.
    """
    errors: list[str] = []

    if password is None:
        return "error", {"password": ["can't be blank"]}

    if not isinstance(password, str):
        return "error", {"password": ["can't be blank"]}

    if len(password) == 0:
        return "error", {"password": ["can't be blank"]}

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