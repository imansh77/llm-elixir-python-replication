"""Module for estimating blog post reading duration."""

import math

WORDS_PER_MINUTE = 200


def get_reading_duration(body: str) -> int:
    """Estimate the reading duration in minutes for a given blog post body.

    Calculates the estimated reading time based on an average reading
    speed of 200 words per minute, where words are determined by
    whitespace-separated tokens. The result is rounded up to the nearest
    whole minute, with a minimum of 1 minute returned regardless of input.

    Args:
        body: The full content of the blog post as a single string.

    Returns:
        An integer representing the estimated reading time in minutes,
        always at least 1.
    """
    word_count = len(body.split())
    minutes = math.ceil(word_count / WORDS_PER_MINUTE)
    return max(minutes, 1)