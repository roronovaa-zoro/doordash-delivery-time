"""Functions you use in more than one cell. In the notebook:

    from src.helpers import average_miss
"""


def average_miss(took, estimate):
    """Mean absolute error: how far off the estimates are on average, early or late."""
    return (took - estimate).abs().mean()
