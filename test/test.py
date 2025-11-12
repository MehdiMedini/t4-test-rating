import pytest
from src.rating import rate_note
@pytest.mark.parametrize("note,rate", [(9,"Unsuccessful"),(7,"Unsuccessful"),(8,"Unsuccessful"),(11,"Acceptable"),(11,"Acceptable")])
def test_rate_notes(note,rate):
    assert rate_note(note) == rate