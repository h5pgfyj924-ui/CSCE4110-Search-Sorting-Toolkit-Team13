"""Terminal menu and reproducible command-line demonstrations."""

import argparse
from collections.abc import Sequence

from .datasets import PATTERNS, benchmark_sorts, make_dataset
from .searching import binary_search, linear_search
from .sorting import SORTS, merge_sort
from .validation import parse_nonnegative_int, run_correctness_checks, sort_is_correct


def _preview(values: Sequence[int], limit: int = 12) -> str:
    if len(values) <= limit:
        return str(list(values))
    return f"{list(values[:limit])} ... ({len(values)} values total)"


def _print_sort_table(values: list[int]) -> None:
    results = benchmark_sorts(values)
    print(f"Input preview: {_preview(values)}")
    print("\nAlgorithm        Comparisons       Swaps          Moves")
    print("-" * 59)
    for stats, output in results:
        print(f"{stats.algorithm:<16}{stats.comparisons:>12,}{stats.swaps:>13,}{stats.moves:>15,}")
        if not sort_is_correct(values, output):
            raise RuntimeError(f"{stats.algorithm} failed validation: output must be sorted and preserve every input value")
    if results:
        print(f"\nSorted output preview: {_preview(results[0][1])}")
    print("All algorithms received independent copies of the same input.")


def _print_searches(values: list[int], target: int) -> None:
    linear = linear_search(values, target)
    ordered = values.copy()
    if any(ordered[index - 1] > ordered[index] for index in range(1, len(ordered))):
        merge_sort(ordered)
        print("Binary Search input was sorted with Merge Sort; preprocessing is not counted.")
    else:
        print("Binary Search uses the already sorted input.")
    binary = binary_search(ordered, target)
    for stats in (linear, binary):
        location = f"index {stats.index}" if stats.index is not None else "not found"
        print(f"{stats.algorithm}: {location}; {stats.comparisons:,} comparisons")


def run_demo(size: int = 100, pattern: str = "random", seed: int = 4110, target: int = -1) -> None:
    values = make_dataset(size, pattern, seed)
    print("Search and Sorting Toolkit - Team 13")
    print(f"Dataset: {pattern}, size={size}, seed={seed}; search target={target}")
    _print_sort_table(values)
    print("\nSearch comparison")
    _print_searches(values, target)
    passed, checks = run_correctness_checks()
    print(f"\nCorrectness checks: {passed}/{checks} passed")


def run_benchmark(sizes: list[int], pattern: str, seed: int) -> None:
    if not sizes or any(size < 0 for size in sizes):
        raise ValueError("benchmark sizes must be a nonempty list of nonnegative integers")
    print(f"Pattern={pattern}; seed={seed}; comparisons and moves use the README definitions")
    print("N       Algorithm          Comparisons       Swaps          Moves")
    print("-" * 75)
    for size in sizes:
        values = make_dataset(size, pattern, seed)
        for stats, output in benchmark_sorts(values):
            if not sort_is_correct(values, output):
                raise RuntimeError(f"{stats.algorithm} failed validation at n={size}")
            print(f"{size:<8}{stats.algorithm:<19}{stats.comparisons:>13,}{stats.swaps:>13,}{stats.moves:>14,}")


def _read_integer(prompt: str, nonnegative: bool = False) -> int:
    while True:
        try:
            raw = input(prompt)
            return parse_nonnegative_int(raw) if nonnegative else int(raw)
        except ValueError as exc:
            print(f"Invalid input: {exc}. Please try again.")


def _read_pattern() -> str:
    while True:
        pattern = input("Dataset type (sorted / reverse / random): ").strip().lower()
        if pattern in PATTERNS:
            return pattern
        print(f"Choose one of: {', '.join(PATTERNS)}.")


def run_menu() -> None:
    print("Search and Sorting Toolkit - Team 13")
    while True:
        print("\n1. Compare sorting algorithms")
        print("2. Compare search algorithms")
        print("3. Run correctness checks")
        print("4. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            size = _read_integer("Dataset size: ", nonnegative=True)
            pattern = _read_pattern()
            seed = _read_integer("Random seed (enter 4110 for the project default): ", nonnegative=True)
            _print_sort_table(make_dataset(size, pattern, seed))
        elif choice == "2":
            size = _read_integer("Dataset size: ", nonnegative=True)
            pattern = _read_pattern()
            seed = _read_integer("Random seed (enter 4110 for the project default): ", nonnegative=True)
            target = _read_integer("Search target: ")
            _print_searches(make_dataset(size, pattern, seed), target)
        elif choice == "3":
            passed, checks = run_correctness_checks()
            print(f"Correctness checks: {passed}/{checks} passed")
        elif choice == "4":
            print("Goodbye.")
            return
        else:
            print("Invalid menu choice. Enter 1, 2, 3, or 4.")


def _nonnegative_argument(raw: str) -> int:
    """Use the same size validation for interactive and command-line inputs."""
    try:
        return parse_nonnegative_int(raw, "size")
    except ValueError as exc:
        raise argparse.ArgumentTypeError(str(exc)) from exc


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Compare search and sorting algorithms.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--demo", action="store_true", help="run a repeatable end-to-end demonstration")
    mode.add_argument("--benchmark", action="store_true", help="print operation counts for selected sizes")
    mode.add_argument("--check", action="store_true", help="run built-in correctness checks")
    parser.add_argument("--size", type=_nonnegative_argument, default=100, help="number of values for a demo")
    parser.add_argument("--sizes", nargs="+", type=_nonnegative_argument, default=[100, 1000, 10000], help="sizes for a benchmark")
    parser.add_argument("--pattern", choices=PATTERNS, default="random")
    parser.add_argument("--seed", type=int, default=4110)
    parser.add_argument("--target", type=int, default=-1)
    args = parser.parse_args(argv)

    if args.demo:
        run_demo(args.size, args.pattern, args.seed, args.target)
    elif args.benchmark:
        run_benchmark(args.sizes, args.pattern, args.seed)
    elif args.check:
        passed, checks = run_correctness_checks()
        print(f"Correctness checks: {passed}/{checks} passed")
        if passed != checks:
            raise SystemExit(1)
    else:
        run_menu()
