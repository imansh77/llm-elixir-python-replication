import math

def get_reading_duration(body: str) -> int:
    """
    Estimates the reading duration in minutes for a given blog post body.
    
    Args:
        body: The blog post content as a string.
    
    Returns:
        int: Estimated reading time in minutes (rounded up, minimum 1).
    """
    words = body.split()
    word_count = len(words)
    minutes = math.ceil(word_count / 200)
    return max(1, minutes)