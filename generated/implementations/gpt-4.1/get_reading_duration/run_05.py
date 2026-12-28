import math

def get_reading_duration(body: str) -> int:
    """
    Estimates the reading duration in minutes for a given blog post body.
    Assumes an average reading speed of 200 words per minute.
    Always returns at least 1 minute.

    Args:
        body (str): The full content of the blog post.

    Returns:
        int: Estimated reading time in minutes, rounded up (minimum 1).
    """
    words = body.split()
    word_count = len(words)
    minutes = math.ceil(word_count / 200) if word_count > 0 else 1
    return max(1, minutes)