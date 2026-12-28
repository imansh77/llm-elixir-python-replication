import math

def get_reading_duration(body: str) -> int:
    """Estimates the reading duration of a blog post in minutes."""
    # Split the body into words based on whitespace
    words = body.split()
    
    # Calculate the number of minutes based on 200 words per minute
    minutes = len(words) / 200
    
    # Return the ceiling of the minutes, with a minimum of 1
    return max(math.ceil(minutes), 1)