def calculate_air_quality(pm25: float) -> str:
    if pm25 <= 12:
        return "good"
    elif pm25 <= 35:
        return "moderate"
    return "unhealthy"