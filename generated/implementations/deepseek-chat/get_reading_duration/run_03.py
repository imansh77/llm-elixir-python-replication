import math

def get_reading_duration(body: str) -> int:
    words = body.split()
    word_count = len(words)
    reading_time = max(1, math.ceil(word_count / 200))
    return reading_time