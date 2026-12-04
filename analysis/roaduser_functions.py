import re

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