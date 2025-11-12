def rate_note(note :int) -> str:
    if note < 10:
        return "Unsuccessful"
    if note >= 10 and note <13:
        return "Acceptable"
    if note == 13:
        return "good"