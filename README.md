# Search and Sorting Toolkit

**CSCE 4110 Algorithms · Team 13 · Fall 2026**

**Team members:** [Anirudh Boosa (@anirudh763)](https://github.com/anirudh763) and [Saahib Gheewala (@h5pgfyj924-ui)](https://github.com/h5pgfyj924-ui)

## Project summary

This terminal toolkit compares two search algorithms and five sorting algorithms on sorted, reverse-sorted, and seeded random integer datasets. It reports key comparisons, swaps, and data moves so the team can compare algorithm work without depending on a computer's clock speed. Each sort receives an independent copy of the same input. The built-in correctness checks cover empty inputs, duplicates, ordered inputs, reverse order, seeded random values, search hits and misses, and invalid sizes.

The project uses Python 3.10 or later and only the Python standard library. No package installation is required.

## Algorithms

| Algorithm | Expected or worst-case time | Extra space | Notes |
|---|---:|---:|---|
| Linear Search | O(n) | O(1) | Works with unsorted input |
| Binary Search | O(log n) | O(1) | Input must already be sorted |
| Bubble Sort | Best O(n), average/worst O(n²) | O(1) | Early exit on an already sorted pass |
| Selection Sort | O(n²) | O(1) | At most n - 1 swaps |
| Insertion Sort | Best O(n), average/worst O(n²) | O(1) | Shifts larger values to the right |
| Merge Sort | O(n log n) | O(n) | Stable, bottom-up implementation |
| Quick Sort | Average O(n log n), worst O(n²) | O(log n) stack | Last-element pivot; ordered input is a worst case |

## Operation-count definitions

- A **search comparison** is one three-way comparison between a dataset value and the target. Each inspected value or binary-search midpoint counts once.
- A **sorting comparison** is one comparison between two data values made by the algorithm.
- A **swap** is an exchange of two different array positions. Swaps are not counted when the positions are identical.
- A **move** is one assignment of a data value. A swap counts as three moves. Insertion Sort counts each right shift and the final key placement when the key changes position. Merge Sort counts each write to its auxiliary or output array and any final copy back.
- Loop-control, index, and bookkeeping checks are excluded. These counts describe the implementation's key comparisons and data writes; they do not measure elapsed time or Python interpreter overhead.

## Repository layout

```text
main.py
src/search_sort_toolkit/
  cli.py
  datasets.py
  models.py
  searching.py
  sorting.py
  validation.py
tests/test_toolkit.py
tests/test_cli.py
scripts/export_results.py
data/*.csv
```

## Setup and execution

1. Install Python 3.10 or later.
2. Download or clone this repository.
3. Open a terminal in the repository folder.
4. Run the interactive menu:

```bash
python3 main.py
```

The menu lets the user compare sorts, compare searches, run correctness checks, or exit. Dataset sizes must be nonnegative integers, including zero. Invalid command-line sizes produce a usage error and exit status 2. The demo and benchmark validate both sorted order and preservation of every input value. Binary Search runs on the sorted dataset; if the selected input is not sorted, the CLI sorts a copy first and reports that preprocessing is excluded from search counts.

## Example usage

Run a repeatable demonstration with all five sorts and both searches:

```bash
python3 main.py --demo --size 1000 --pattern random --seed 4110 --target -1
```

Compare sorting counts at the required sizes:

```bash
python3 main.py --benchmark --sizes 100 1000 10000 --pattern random --seed 4110
```

Run the built-in correctness suite:

```bash
python3 main.py --check
```

Run the unit tests:

```bash
python3 -m unittest discover -s tests -v
```

Regenerate the CSV result tables included in `data/`:

```bash
python3 scripts/export_results.py
```

The random generator uses seed 4110 for the included results. It generates each value from 0 through 10n, so duplicate values may occur. The full input is generated in memory; the CLI prints previews for large arrays rather than flooding the terminal.

## Small search example with expected output

For a short successful search that is easy to reproduce during the demonstration, run:

```bash
python3 main.py --demo --size 10 --pattern sorted --target 5
```

The input is `[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]`. The search section should report:

```text
Binary Search uses the already sorted input.
Linear Search: index 5; 6 comparisons
Binary Search: index 5; 3 comparisons
```

Indices start at zero. On unsorted input, Linear Search returns an index into the original dataset, while Binary Search returns an index into its sorted copy. Those indices can differ even when both searches find the same target. With duplicate values, Binary Search returns a matching position and does not promise the first occurrence.

## Results and interpretation

The included CSV files contain exact operation counts for the stated input sizes and seed. They are generated by the source code and can be regenerated with `scripts/export_results.py`. They are not wall-clock benchmarks.

On the seeded random inputs, Merge Sort and Quick Sort used far fewer key comparisons than the three elementary sorts as n grew from 100 to 10,000. Quick Sort was efficient for this seed, but its last-element pivot uses quadratic comparisons on sorted and reverse-sorted inputs. Merge Sort kept its comparison count near n log n across all three tested patterns and used O(n) auxiliary storage. For search, Binary Search inspected far fewer values on sorted input, while Linear Search also supports unsorted input.

## Known limitations

- Quick Sort uses the last element as its pivot. Sorted and reverse-sorted inputs therefore expose its O(n²) worst case; randomized or median-of-three pivot selection would reduce this risk.
- Search and sort counts exclude elapsed time, memory allocation cost, and Python interpreter overhead.
- Binary Search requires nondecreasing input. The CLI sorts a separate copy before binary searching unsorted data; that preprocessing cost is shown separately and is not included in the search count.
- The toolkit accepts integer values and generates datasets in memory.

## Final submission links

- [Public repository](https://github.com/h5pgfyj924-ui/CSCE4110-Search-Sorting-Toolkit-Team13)
- [Final report PDF](docs/CSCE4110_Final_Report_Team13.pdf)
- [Word-for-word recording script](DEMO_SCRIPT.md)
- [Canvas submission checklist](SUBMISSION_CHECKLIST.md)

The demonstration video still needs to be recorded and uploaded. Add its publicly accessible link to the Canvas submission. The automated suite currently contains 10 tests, and the built-in correctness suite contains 53 checks.
