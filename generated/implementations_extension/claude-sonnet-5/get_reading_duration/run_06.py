import math

WORDS_PER_MINUTE = 200


def get_reading_duration(body: str) -> int:
    """Estimate the reading duration of a blog post in minutes.

    Uses an average reading speed of 200 words per minute, where words
    are determined by whitespace-splitting the input string. The result
    is rounded up to the nearest whole minute, with a minimum of 1.

    Args:
        body: The full content of the blog post as a single string.

    Returns:
        The estimated reading time in minutes, always at least 1.
    """
    word_count = len(body.split())

    if word_count == 0:
        return 1

    minutes = math.ceil(word_count / WORDS_PER_MINUTE)
    return max(minutes, 1)