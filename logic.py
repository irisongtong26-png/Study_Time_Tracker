
def check_study(subject, duration):
    if not subject.strip():
        return False, "Please enter a subject.", ""

    if not isinstance(duration, int) or isinstance(duration, bool):
        return False, "Duration must be a whole number.", ""

    if duration < 1 or duration > 240:
        return False, "Duration must be 1-240 minutes.", ""

    if duration < 30:
        level = "Short"
    elif duration < 60:
        level = "Medium"
    else:
        level = "Long"

    return True, "Data is valid.", level
