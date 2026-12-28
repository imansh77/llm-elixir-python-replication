import math

def get_reading_duration(body: str) -> int:
    words = body.split()
    word_count = len(words) if words else 0
    reading_time = math.ceil(word_count / 200)
    return max(reading_time, 1)