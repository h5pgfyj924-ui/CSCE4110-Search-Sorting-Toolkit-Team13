"""Input checks and correctness checks used by the CLI and test suite."""

from collections import Counter

from .datasets import make_dataset
from .searching import binary_search, linear_search
from .sorting import SORTS


def parse_nonnegative_int(raw: str, field_name: str = "value") -> int:
    """Parse a base-10 integer and reject negative values with a clear error."""
    try:
        value = int(raw)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{field_name} must be an integer") from exc
    if value < 0:
        raise ValueError(f"{field_name} must be zero or greater")
    return value


def is_nondecreasing(values: list[int]) -> bool:
    return all(values[index - 1] <= values[index] for index in range(1, len(values)))


def sort_is_correct(original: list[int], result: list[int]) -> bool:
    """Check ordering and preservation of every input value."""
    return is_nondecreasing(result) and Counter(original) == Counter(result)


def run_correctness_checks() -> tuple[int, int]:
    """Check all sorts and searches across edge and structured input cases."""
    cases = [
        ("empty", []),
        ("single", [7]),
        ("sorted", [1, 2, 3, 4]),
        ("reverse", [4, 3, 2, 1]),
        ("duplicates", [3, 1, 3, 2, 1, 2]),
        ("seeded random", make_dataset(25, "random", 4110)),
    ]
    checks = 0
    passed = 0

    for _, original in cases:
        expected = sorted(original)
        for sort_function in SORTS.values():
            working = original.copy()
            sort_function(working)
            checks += 1
            passed += int(working == expected and sort_is_correct(original, working))

        for target in (None, original[0] if original else None, 10_000):
            if target is None:
                continue
            linear = linear_search(original, target)
            checks += 1
            linear_correct = (
                linear.index is None if target not in original
                else linear.index is not None and original[linear.index] == target
            )
            passed += int(linear_correct)

            ordered = expected
            binary = binary_search(ordered, target)
            checks += 1
            binary_correct = (
                binary.index is None if target not in ordered
                else binary.index is not None and ordered[binary.index] == target
            )
            passed += int(binary_correct)

    checks += 1
    try:
        parse_nonnegative_int("-1", "size")
    except ValueError:
        passed += 1

    return passed, checks
