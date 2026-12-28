import math

def get_reading_duration(body: str) -> int:
    """
    Estimates the reading duration of a blog post in minutes.

    Args:
    body (str): The full content of the blog post.

    Returns:
    int: The estimated reading time in minutes, rounded up (minimum of 1).
    """
    # Split the input string into words based on whitespace
    words = body.split()
    
    # Count the number of words
    word_count = len(words)
    
    # Calculate the reading time in minutes, assuming 200 words per minute
    reading_time_minutes = word_count / 200
    
    # Return the reading time rounded up to the nearest minute, with a minimum of 1
    return max(1, math.ceil(reading_time_minutes))