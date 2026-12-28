import math

WORDS_PER_MINUTE = 200


def get_reading_duration(body: str) -> int:
    """Estimate reading duration (in minutes) for the given blog post body.

    Reading speed is assumed to be 200 words per minute. Words are counted
    as whitespace-separated tokens. The result is always rounded up and
    will never be less than 1 minute, even for empty or whitespace-only
    input.

    Args:
        body: The full content of the blog post as a single string.

    Returns:
        The estimated reading time in minutes, as a positive integer.
    """
    word_count = len(body.split())

    if word_count == 0:
        return 1

    minutes = math.ceil(word_count / WORDS_PER_MINUTE)

    return max(minutes, 1)