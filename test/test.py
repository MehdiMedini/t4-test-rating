from src.rating import rate_note
def test_9_returns_unsuccessful():
    assert rate_note(9) == "Unsuccessful"
def test_10_returns_acceptable():
    assert rate_note(10) == "Acceptable"
def test_7_returns_unsuccessful():
    assert rate_note(7) == "Unsuccessful"
def test_8_returns_unsuccessful():
    assert rate_note(8) == "Unsuccessful"