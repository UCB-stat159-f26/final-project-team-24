import pandas as pd

from functions.call_source_functions import call_source_shares


def test_call_source_shares():
    counts = pd.DataFrame({"911 Call": [1, 4], "Telephone": [3, 0]})
    expected = pd.DataFrame({"911 Call": [25.0, 100.0], "Telephone": [75.0, 0.0]})
    pd.testing.assert_frame_equal(call_source_shares(counts), expected)
