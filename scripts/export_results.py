"""Regenerate the sample CSV operation-count tables in data/."""

import csv
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from search_sort_toolkit.datasets import benchmark_sorts, make_dataset
from search_sort_toolkit.searching import binary_search, linear_search


DATA_DIR = PROJECT_ROOT / "data"
SEED = 4110


def write_csv(name: str, headers: list[str], rows: list[tuple[object, ...]]) -> None:
    DATA_DIR.mkdir(exist_ok=True)
    with (DATA_DIR / name).open("w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output)
        writer.writerow(headers)
        writer.writerows(rows)


def main() -> None:
    growth_rows = []
    for size in (100, 1000, 10000):
        values = make_dataset(size, "random", SEED)
        for stats, _ in benchmark_sorts(values):
            growth_rows.append((size, "random", SEED, stats.algorithm, stats.comparisons, stats.swaps, stats.moves))
    write_csv(
        "benchmark_results_random_seed4110.csv",
        ["n", "pattern", "seed", "algorithm", "comparisons", "swaps", "moves"],
        growth_rows,
    )

    pattern_rows = []
    for pattern in ("sorted", "reverse", "random"):
        values = make_dataset(1000, pattern, SEED)
        for stats, _ in benchmark_sorts(values):
            pattern_rows.append((1000, pattern, SEED, stats.algorithm, stats.comparisons, stats.swaps, stats.moves))
    write_csv(
        "pattern_comparison_n1000_seed4110.csv",
        ["n", "pattern", "seed", "algorithm", "comparisons", "swaps", "moves"],
        pattern_rows,
    )

    ordered = list(range(10000))
    search_rows = []
    scenarios = (
        ("first value", 0),
        ("middle value", 5000),
        ("last value", 9999),
        ("absent below range", -1),
        ("absent above range", 10000),
    )
    for label, target in scenarios:
        for result in (linear_search(ordered, target), binary_search(ordered, target)):
            search_rows.append((10000, label, target, result.algorithm, result.index, result.comparisons))
    write_csv(
        "search_results_n10000_sorted.csv",
        ["n", "scenario", "target", "algorithm", "index", "comparisons"],
        search_rows,
    )
    print(f"Wrote result tables to {DATA_DIR.relative_to(PROJECT_ROOT)}/")


if __name__ == "__main__":
    main()
