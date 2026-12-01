"""Regression coverage for invalid sizes and corrupted sorting output."""

import contextlib
import io
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from search_sort_toolkit import cli
from search_sort_toolkit.models import SortStats


class CommandLineTests(unittest.TestCase):
    def test_invalid_sizes_exit_cleanly_without_running_algorithms(self):
        cases = [
            ["--benchmark", "--sizes", "-1"],
            ["--benchmark", "--sizes", "3", "-1"],
            ["--benchmark", "--sizes", "abc"],
            ["--demo", "--size", "-1"],
        ]
        for args in cases:
            with self.subTest(args=args):
                error = io.StringIO()
                with contextlib.redirect_stderr(error), patch.object(cli, "make_dataset") as generate:
                    with self.assertRaises(SystemExit) as raised:
                        cli.main(args)
                self.assertEqual(raised.exception.code, 2)
                self.assertIn("size must be", error.getvalue())
                self.assertNotIn("Traceback", error.getvalue())
                generate.assert_not_called()

    def test_zero_size_benchmark_and_demo_are_valid(self):
        for args in (["--benchmark", "--sizes", "0"], ["--demo", "--size", "0"]):
            with self.subTest(args=args), contextlib.redirect_stdout(io.StringIO()) as output:
                cli.main(args)
                self.assertIn("Bubble Sort", output.getvalue())

    def test_benchmark_rejects_lost_or_duplicated_values(self):
        # Both corrupt outputs are sorted; ordering checks alone accept them.
        for corrupted in ([1, 2], [1, 1, 2]):
            with self.subTest(output=corrupted):
                fake = [(SortStats("Faulty Sort", 0, 0, 0), corrupted)]
                with patch.object(cli, "benchmark_sorts", return_value=fake):
                    with contextlib.redirect_stdout(io.StringIO()):
                        with self.assertRaisesRegex(RuntimeError, "Faulty Sort.*failed validation"):
                            cli.run_benchmark([3], "sorted", 4110)

    def test_demo_table_rejects_corrupted_values(self):
        fake = [(SortStats("Faulty Sort", 0, 0, 0), [1, 1, 2])]
        with patch.object(cli, "benchmark_sorts", return_value=fake):
            with contextlib.redirect_stdout(io.StringIO()):
                with self.assertRaisesRegex(RuntimeError, "preserve every input value"):
                    cli._print_sort_table([0, 1, 2])


if __name__ == "__main__":
    unittest.main()
