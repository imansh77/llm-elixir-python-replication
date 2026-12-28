import math

def get_reading_duration(body: str) -> int:
    """Estimates reading duration in minutes based on word count.
    
    Args:
        body: The text content to analyze.
    
    Returns:
        int: Estimated minutes to read (rounded up, minimum 1).
    """
    words = body.split()
    word_count = len(words)
    minutes = math.ceil(word_count / 200)
    return max(1, minutes)