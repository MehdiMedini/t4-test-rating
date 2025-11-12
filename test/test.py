import pytest
from src.rating import rate_note
@pytest.mark.parametrize("note", [9, 7, 8])
def test_unsuccessful_notes(note):
    assert rate_note(note) == "Unsuccessful"
def test_10_returns_acceptable():
    assert rate_note(10) == "Acceptable"
def test_11_returns_acceptable():
    assert rate_note(11) == "Acceptable"