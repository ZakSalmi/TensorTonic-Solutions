import pandas as pd

def concat_dataframes(dfs: list) -> list:
    """
    Returns [shape, data], with shape [rows, columns] and data a dictionary of lists.
    """
    frames = [pd.DataFrame(l) for l in dfs]
    x = pd.concat(frames)
    return [list(x.shape), x.to_dict("list")]