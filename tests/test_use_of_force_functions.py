import pandas as pd
from functions.use_of_force_functions import highest_force_level


def test_highest_level_per_incident():
    data = pd.DataFrame({
        "Incident Number": [101, 101, 102],
        "Use of Force Level": ["Level 2", "Level 1", "Level 3"]})
    result = highest_force_level(data)
    assert result.to_dict() == {101: 2, 102: 3}

def test_incident_with_no_recorded_level():
    data = pd.DataFrame({
        "Incident Number": [103],
        "Use of Force Level": ["Not Appl"]})
    result = highest_force_level(data)
    assert pd.isna(result.loc[103])