import pandas as pd

def merge_dataframes(left: dict, right: dict, on: str, how: str) -> dict:
    """
    Returns a dictionary of merged column lists, with NaN for unmatched cells.
    """
    left = pd.DataFrame(left)
    right = pd.DataFrame(right)
    merged = pd.merge(left, right, on=on, how=how)
    return merged.to_dict("list")
