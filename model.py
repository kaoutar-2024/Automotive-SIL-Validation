def classify(value):
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        return "invalid"
    if not -20 <= value <= 60:
        return "invalid"
    return "warm" if value >= 30 else "normal"
