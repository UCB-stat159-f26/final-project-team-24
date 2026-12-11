import pandas as pd


def call_source_shares(counts: pd.DataFrame) -> pd.DataFrame:
    """Return percentages rounded to one decimal place.

    Rows represent call types and columns represent call sources.
    Each percentage uses the total count for its row.
    """
    totals = counts.sum(axis=1)
    return counts.div(totals, axis=0).mul(100).round(1)
