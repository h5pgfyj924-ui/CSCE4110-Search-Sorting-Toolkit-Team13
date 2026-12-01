"""Linear and binary search with explicit logical comparison counts."""

from collections.abc import Sequence

from .models import SearchStats


def _compare(left: int, right: int) -> int:
    """Return -1, 0, or 1 using one logical key comparison."""
    if left < right:
        return -1
    if left > right:
        return 1
    return 0


def linear_search(values: Sequence[int], target: int) -> SearchStats:
    """Find target by scanning from the beginning; works on any sequence."""
    comparisons = 0
    for index, value in enumerate(values):
        comparisons += 1
        if _compare(value, target) == 0:
            return SearchStats("Linear Search", index, comparisons)
    return SearchStats("Linear Search", None, comparisons)


def binary_search(values: Sequence[int], target: int) -> SearchStats:
    """Find target in a nondecreasing sequence using iterative binary search.

    The caller must provide sorted input. The count includes one three-way
    logical comparison for each midpoint inspected.
    """
    low = 0
    high = len(values) - 1
    comparisons = 0

    while low <= high:
        middle = (low + high) // 2
        comparisons += 1
        relation = _compare(values[middle], target)
        if relation == 0:
            return SearchStats("Binary Search", middle, comparisons)
        if relation < 0:
            low = middle + 1
        else:
            high = middle - 1

    return SearchStats("Binary Search", None, comparisons)
