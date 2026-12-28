"""Module for validating user password strength and presence."""

import re
from typing import Optional, Union


def validate_password(
    password: Optional[str],
) -> tuple[str, dict[str, Union[str, list[str]]]]:
    """Validate the strength and presence of a user's password.

    Args:
        password: The password value to validate. May be None.

    Returns:
        A tuple of ("ok", {"password": password}) if the password is valid,
        or ("error", error_map) with detailed field errors otherwise.
    """
    errors: list[str] = []

    if password is None:
        return "error", {"password": ["can't be blank"]}

    if not isinstance(password, str):
        return "error", {"password": ["can't be blank"]}

    if password == "":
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


if __name__ == "__main__":
    print(validate_password(None))
    print(validate_password("weakpassword"))
    print(validate_password("StrongP@ssw0rd!"))