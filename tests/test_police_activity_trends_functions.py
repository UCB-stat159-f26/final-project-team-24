import pandas as pd
import pytest
import matplotlib.pyplot as plt
from functions.police_activity_trends_functions import percent_by, plot_activity_ts

def test_percent_by_hour():
    # 3 of 4 events at 1 AM and 1 at 5 AM should give 75% and 25%
    data = pd.DataFrame({"DateTime": pd.to_datetime([
        "2024-01-01 01:00", "2024-01-02 01:30", "2024-01-03 01:45", "2024-01-04 05:00"])})
    result = percent_by(data, "hour")
    assert result.to_dict() == {1: 75.0, 5: 25.0}

def test_percent_by_weekday():
    # Dec 7 and 14, 2026 are Mondays (0), Dec 8 is a Tuesday (1), Dec 13 is a Sunday (6)
    data = pd.DataFrame({"DateTime": pd.to_datetime(["2026-12-07", "2026-12-14", "2026-12-08", "2026-12-13"])})
    result = percent_by(data, "weekday")
    assert result.to_dict() == {0: 50.0, 1: 25.0, 6: 25.0}

def test_percent_by_month_sums_to_100():
    # 3 events in January and 1 in February; percents should add up to 100
    data = pd.DataFrame({"DateTime": pd.to_datetime(["2024-01-05", "2024-01-20", "2024-01-31", "2024-02-10"])})
    result = percent_by(data, "month")
    assert list(result) == pytest.approx([75.0, 25.0])
    assert result.sum() == pytest.approx(100)

def test_percent_by_bad_period():
    # A typo in period should raise an error instead of silently using months
    data = pd.DataFrame({"DateTime": pd.to_datetime(["2024-01-01"])})
    with pytest.raises(ValueError):
        percent_by(data, "year")

def test_plot_activity_ts_lines_and_labels():
    # Check the chart has 3 labeled lines and the right title and axis labels
    s = pd.Series([1, 2, 3])
    ax = plot_activity_ts(s, s, s, title="T", xlabel="X", ylabel="Y")
    try:
        assert len(ax.get_lines()) == 3
        assert [t.get_text() for t in ax.get_legend().get_texts()] == ["Stops", "Crimes", "Calls"]
        assert ax.get_title() == "T"
        assert ax.get_xlabel() == "X"
        assert ax.get_ylabel() == "Y"
    finally:
        plt.close(ax.figure)