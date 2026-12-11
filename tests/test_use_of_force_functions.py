import pandas as pd
from functions.use_of_force_functions import highest_force_level, force_type_percentages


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

def test_force_type_percentages_by_year():
    data = pd.DataFrame({
        "Year": [2022, 2022, 2022, 2022, 2023],
        "Incident Number": [1, 1, 1, 2, 3],
        "Use of Force Type": ["Grab", "Grab", "Push", "Push", "Grab"]})
    result = force_type_percentages(data, "Year")

    assert result.loc[2022, "Grab"] == 50
    assert result.loc[2022, "Push"] == 100
    assert result.loc[2023, "Grab"] == 100
    assert result.loc[2023, "Push"] == 0