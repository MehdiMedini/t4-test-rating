def rate_note(note :int) -> str:
    if note == 9 or note == 7:
        return "Unsuccessful"
    if note == 10:
        return "Acceptable"
    if note == 8:
        return "Unsuccessful"