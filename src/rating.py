def rate_note(note :int) -> str:
    if note < 10:
        return "Unsuccessful"
    if note >= 10 and note <13:
        return "Acceptable"
    if note >= 13 and note <14:
        return "good"
    if note >= 14 and note <16:
        return "very good"
    if note >= 16 and note <=20:
        return "excellent"