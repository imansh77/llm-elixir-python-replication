import math

def get_reading_duration(body: str) -> int:
    """Estimate reading time in minutes based on word count and reading speed.
    
    Args:
        body: Content of the blog post.
    
    Returns:
        Estimated reading time in minutes (rounded up, minimum 1).
    """
    words = body.split()
    word_count = len(words)
    minutes = max(1, math.ceil(word_count / 200))
    return minutes