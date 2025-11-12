import pytest
from src.rating import rate_note
@pytest.mark.parametrize("note,rate", [(9,"Unsuccessful"),(7,"Unsuccessful"),(8,"Unsuccessful"),(10,"Acceptable"),(11,"Acceptable"),(13,"good"),(15,"very good"),(17,"excellent")])
def test_rate_notes(note,rate):
    assert rate_note(note) == rate