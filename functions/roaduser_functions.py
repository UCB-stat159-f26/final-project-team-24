import re
import pandas as pd

def classify_road_users(involved_objects: str) -> str:
    """
    Classify a collision by pedestrian and bicyclist involvement.

    Parameters:
        - involved_objects (str): The non-missing value from the
          "Involved Objects" column for one collision
          (e.g., "1 Car, 1 Pedestrian"). Electric bikes count as bicycles.

    Returns:
        str: One of "Both", "Pedestrian, no bicyclist",
        "Bicyclist, no pedestrian", or "Neither".
    """
    objects = involved_objects.lower()
    has_pedestrian = bool(re.search(r"\bpedestrian\b", objects))
    has_bicyclist = bool(re.search(r"\b(?:bicycle|electric bike)\b", objects))

    if has_pedestrian and has_bicyclist:
        return "Both"
    if has_pedestrian:
        return "Pedestrian, no bicyclist"
    if has_bicyclist:
        return "Bicyclist, no pedestrian"
    return "Neither"



def summarize_severity(collisions: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate the share of serious or fatal crashes by road-user group.

    Parameters:
    - collisions (pd.DataFrame): Classified collisions with "Road User Group" and "Injury Severity" columns.

    Returns:
    - pd.DataFrame: One row per comparison group, with the serious or
        fatal count, known-severity count, and percentage. Crashes
        nvolving both groups are excluded from the comparison.
        Missing and unspecified severities are excluded from the counts.
    """
    groups = ["Pedestrian, no bicyclist", "Bicyclist, no pedestrian", "Neither"]
    severity = collisions["Injury Severity"].str.strip()
    known_severity = severity.notna() & ~severity.isin(["", "Unspecified Injury"])
    included = collisions["Road User Group"].isin(groups) & known_severity

    comparison = collisions.loc[included, ["Road User Group"]].copy()
    comparison["serious_or_fatal"] = severity.loc[included].isin(
        ["Serious Injury", "Fatal"]
    )

    summary = (
        comparison.groupby("Road User Group")
            .agg(
            serious_or_fatal=("serious_or_fatal", "sum"),
            known_severity=("serious_or_fatal", "size"),
        )
        .reindex(groups, fill_value=0)
    )
    summary["percent_serious_or_fatal"] = (
        100 * summary["serious_or_fatal"]
        / summary["known_severity"].where(summary["known_severity"] > 0)
    )
    return summary.reset_index()