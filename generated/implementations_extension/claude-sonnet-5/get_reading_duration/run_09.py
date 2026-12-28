"""Module for estimating blog post reading duration."""

import math

WORDS_PER_MINUTE = 200


def get_reading_duration(body: str) -> int:
    """Estimate the reading duration of a blog post in minutes.

    Calculates the number of whitespace-separated words in the given
    text and divides by an average reading speed of 200 words per
    minute, rounding up to the nearest whole minute. The result is
    always at least 1 minute.

    Args:
        body: The full content of the blog post as a single string.

    Returns:
        The estimated reading time in minutes, rounded up, with a
        minimum value of 1.
    """
    word_count = len(body.split())

    if word_count == 0:
        return 1

    minutes = math.ceil(word_count / WORDS_PER_MINUTE)

    return max(minutes, 1)