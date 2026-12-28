"""Module for estimating blog post reading duration."""

import math

WORDS_PER_MINUTE = 200


def get_reading_duration(body: str) -> int:
    """Estimate reading time in minutes for a given blog post body.

    Args:
        body: The full content of the blog post as a single string.

    Returns:
        An integer representing the estimated reading time in minutes,
        rounded up, with a minimum value of 1.
    """
    word_count = len(body.split())
    minutes = math.ceil(word_count / WORDS_PER_MINUTE)
    return max(minutes, 1)


if __name__ == '__main__':
    print(get_reading_duration(
        "This is a simple blog post with about fifty words total ..."
    ))
    print(get_reading_duration("word " * 450))
    print(get_reading_duration(""))