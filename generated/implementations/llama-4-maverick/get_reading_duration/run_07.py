import math

def get_reading_duration(body: str) -> int:
    """Estimates the reading duration of a blog post in minutes."""
    # Split the body into words based on whitespace
    words = body.split()
    
    # Calculate the number of minutes based on 200 words per minute
    minutes = len(words) / 200
    
    # Return the estimated reading time in minutes, rounded up to the nearest integer
    return max(1, math.ceil(minutes))