from src.rating import rate_note
def test_9_returns_unsuccessful():
    assert rate_note(9) == "Unsuccessful"