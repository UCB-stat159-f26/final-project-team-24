import pandas as pd
import pytest
import matplotlib.pyplot as plt
from functions.roaduser_functions import classify_road_users, summarize_severity, plot_severity

def test_collision_involving_a_pedestrian():
    # Test that collisions involving pedestrians are marked correctly
    group = classify_road_users("1 Car, 1 Pedestrian")
    assert group == "Pedestrian, no bicyclist"

def test_collision_involving_a_bicyclist():
    # Test that collisions involving bicyclists are marked correctly
    group = classify_road_users("1 Bicycle, 1 Car")
    assert group == "Bicyclist, no pedestrian"

def test_electric_bike_counts_as_bicycle():
    # Test that collisions involving electric bikes are included w/ bicyclists
    group = classify_road_users("1 Electric Bike")
    assert group == "Bicyclist, no pedestrian"

def test_collision_involving_both():
    # Test that collisions involving both are marked as both
    group = classify_road_users("1 Bicycle, 1 Pedestrian")
    assert group == "Both"

def test_motorcycle_counts_as_neither():
    # Test that collisions involving motorcycles are marked as neither
    group = classify_road_users("1 Motorcycle")
    assert group == "Neither"


def test_summarize_severity_excludes_unspecified_and_both():
    # Check severity counts and exclusions for the road-user comparison
    pedestrian = "Pedestrian, no bicyclist"
    collisions = pd.DataFrame({
        "Road User Group": [pedestrian] * 4 + ["Both"],
        "Injury Severity": [
            "Serious Injury",
            "Fatal",
            "Minor Injury",
            "Unspecified Injury",
            "Fatal",
        ],
    })

    summary = summarize_severity(collisions).set_index("Road User Group")
    row = summary.loc[pedestrian]

    # Serious Injury and Fatal count in the numerator. Minor Injury also
    # counts in the denominator, while Unspecified Injury is excluded.
    assert row["serious_or_fatal"] == 2
    assert row["known_severity"] == 3
    assert row["percent_serious_or_fatal"] == pytest.approx(100 * 2 / 3)
    assert "Both" not in summary.index


def test_plot_severity_bar_widths_and_labels():
    # Check that the chart shows the accurate percentages and counts from the summary
    summary = pd.DataFrame({
        "Road User Group": [
            "Pedestrian, no bicyclist",
            "Bicyclist, no pedestrian",
            "Neither",
        ],
        "serious_or_fatal": [1, 2, 0],
        "known_severity": [4, 4, 4],
        "percent_serious_or_fatal": [25.0, 50.0, 0.0],
    })

    ax = plot_severity(summary)
    try:
        assert [bar.get_width() for bar in ax.patches] == pytest.approx(
            [25.0, 50.0, 0.0]
        )
        assert [label.get_text() for label in ax.texts] == [
            "25.0% (1/4)",
            "50.0% (2/4)",
            "0.0% (0/4)",
        ]
    finally:
        plt.close(ax.figure)