def get_reading_duration(body: str) -> int:
    words = len(body.split())
    reading_speed = 200  # words per minute
    duration = max(1, (words + reading_speed - 1) // reading_speed)
    return duration