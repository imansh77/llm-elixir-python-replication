import math

def get_reading_duration(body: str) -> int:
    words = body.split()
    word_count = len(words)
    reading_speed = 200  # words per minute
    duration = max(1, math.ceil(word_count / reading_speed))
    return duration