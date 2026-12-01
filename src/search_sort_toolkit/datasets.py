"""Deterministic dataset creation and fair-copy benchmarking helpers."""

import random
from collections.abc import Iterable

from .models import SortStats
from .sorting import SORTS

PATTERNS = ("sorted", "reverse", "random")


def make_dataset(size: int, pattern: str, seed: int = 4110) -> list[int]:
    """Create a dataset of a requested shape using a repeatable random seed."""
    if isinstance(size, bool) or not isinstance(size, int) or size < 0:
        raise ValueError("size must be a nonnegative integer")
    if pattern not in PATTERNS:
        raise ValueError(f"pattern must be one of: {', '.join(PATTERNS)}")

    ordered = list(range(size))
    if pattern == "sorted":
        return ordered
    if pattern == "reverse":
        return list(reversed(ordered))
    generator = random.Random(seed)
    upper_bound = max(1, size * 10)
    return [generator.randint(0, upper_bound) for _ in range(size)]


def benchmark_sorts(values: Iterable[int]) -> list[tuple[SortStats, list[int]]]:
    """Run every sort on an identical independent copy of the input."""
    original = list(values)
    results: list[tuple[SortStats, list[int]]] = []
    for sort_function in SORTS.values():
        working = original.copy()
        stats = sort_function(working)
        results.append((stats, working))
    return results
