def get_reading_duration(body: str) -> int:
    words = body.split()
    word_count = len(words)
    reading_speed = 200  # words per minute
    duration = max(1, -(-word_count // reading_speed))  # Ceiling division
    return duration