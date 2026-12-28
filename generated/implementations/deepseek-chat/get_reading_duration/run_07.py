import math

def get_reading_duration(body: str) -> int:
    """Calculate estimated reading time in minutes from text body.
    
    Args:
        body: Text content to analyze.
    
    Returns:
        Reading time in whole minutes (rounded up), minimum 1.
    """
    if not body.strip():
        return 1
    
    words = body.split()
    minutes = math.ceil(len(words) / 200)
    return max(minutes, 1)