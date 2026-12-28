import math

WORDS_PER_MINUTE = 200


def get_reading_duration(body: str) -> int:
    """Estimate reading duration in minutes for a given blog post body.

    Args:
        body: The full content of the blog post as a single string.

    Returns:
        The estimated reading time in minutes, rounded up, with a minimum
        of 1 minute.
    """
    word_count = len(body.split())
    minutes = math.ceil(word_count / WORDS_PER_MINUTE)
    return max(minutes, 1)