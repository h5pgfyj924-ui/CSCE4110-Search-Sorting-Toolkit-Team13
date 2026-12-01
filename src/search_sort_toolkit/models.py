"""Result types shared by the toolkit's algorithms."""

from dataclasses import dataclass


@dataclass(frozen=True)
class SearchStats:
    algorithm: str
    index: int | None
    comparisons: int


@dataclass(frozen=True)
class SortStats:
    algorithm: str
    comparisons: int
    swaps: int
    moves: int
