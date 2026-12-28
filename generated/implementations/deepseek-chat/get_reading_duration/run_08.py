import math

def get_reading_duration(body: str) -> int:
    """
    Estimates how many minutes it takes to read a blog post based on its body text.
    
    Args:
        body: The full content of the blog post as a single string.
    
    Returns:
        An integer representing the estimated reading time in minutes, rounded up.
        Minimum return value is 1.
    """
    words = body.split()
    word_count = len(words)
    minutes = math.ceil(word_count / 200)
    return max(minutes, 1)