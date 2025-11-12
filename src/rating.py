def rate_note(note :int) -> str:
    if note < 10:
        return "Unsuccessful"
    if note >= 10 & note <13:
        return "Acceptable"