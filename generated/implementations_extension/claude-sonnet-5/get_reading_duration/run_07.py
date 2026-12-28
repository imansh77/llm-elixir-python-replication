"""Module for estimating blog post reading duration."""

import math

WORDS_PER_MINUTE = 200


def get_reading_duration(body: str) -> int:
    """Estimate reading time in minutes for the given blog post body.

    Args:
        body: The full content of the blog post as a single string.

    Returns:
        Estimated reading time in minutes, rounded up, with a minimum
        of 1 minute.
    """
    word_count = len(body.split())
    if word_count == 0:
        return 1

    minutes = math.ceil(word_count / WORDS_PER_MINUTE)
    return max(1, minutes)