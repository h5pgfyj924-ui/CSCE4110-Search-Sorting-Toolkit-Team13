"""Unit tests for the algorithms, edge cases, and input validation."""

import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from search_sort_toolkit.datasets import benchmark_sorts, make_dataset
from search_sort_toolkit.searching import binary_search, linear_search
from search_sort_toolkit.sorting import SORTS
from search_sort_toolkit.validation import parse_nonnegative_int, run_correctness_checks, sort_is_correct


class SortingTests(unittest.TestCase):
    def test_all_sorts_cover_edge_and_duplicate_inputs(self):
        examples = [[], [4], [1, 2, 3], [3, 2, 1], [2, 1, 2, 0, 1], make_dataset(50, "random", 4110)]
        for original in examples:
            for name, sort_function in SORTS.items():
                with self.subTest(case=original, algorithm=name):
                    actual = original.copy()
                    sort_function(actual)
                    self.assertEqual(actual, sorted(original))
                    self.assertTrue(sort_is_correct(original, actual))

    def test_benchmark_uses_same_input_and_independent_outputs(self):
        values = [5, 2, 8, 2, -1]
        results = benchmark_sorts(values)
        self.assertEqual(values, [5, 2, 8, 2, -1])
        self.assertEqual(len(results), len(SORTS))
        self.assertTrue(all(result == sorted(values) for _, result in results))


class SearchTests(unittest.TestCase):
    def test_linear_search_hit_miss_and_empty(self):
        self.assertEqual(linear_search([4, 8, 2], 4).index, 0)
        self.assertEqual(linear_search([4, 8, 2], 9).index, None)
        self.assertEqual(linear_search([], 9).comparisons, 0)
        self.assertEqual(linear_search([4, 8, 2], 9).comparisons, 3)

    def test_binary_search_hit_miss_and_empty(self):
        self.assertEqual(binary_search([1, 3, 5, 7, 9], 5).index, 2)
        self.assertIsNone(binary_search([1, 3, 5, 7, 9], 6).index)
        self.assertEqual(binary_search([], 6).comparisons, 0)


class ValidationTests(unittest.TestCase):
    def test_size_validation(self):
        self.assertEqual(parse_nonnegative_int("0", "size"), 0)
        for raw in ("-1", "abc"):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                parse_nonnegative_int(raw, "size")

    def test_builtin_correctness_check_suite(self):
        passed, checks = run_correctness_checks()
        self.assertEqual(passed, checks)


if __name__ == "__main__":
    unittest.main()
