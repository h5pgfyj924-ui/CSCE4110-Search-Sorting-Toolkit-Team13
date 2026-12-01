# Team 13 demonstration: speaking script and screen actions

Suggested duration: 5–7 minutes. This is a suggested length; the supplied final guidelines do not specify a duration. Both members must speak a meaningful portion. Use the final code on `main` for the recording.

## Prepare the recording

1. Open the repository folder in a code editor and a terminal. Make the terminal text large enough to read.
2. Have both members join the same Zoom meeting, test both microphones, share the application window, and start recording using the recording option available to the host. Screen sharing alone does not save a recording.
3. Run `python3 -m unittest discover -s tests -v` before recording. Expect 10 tests to pass. Use Python 3.10 or later; no third-party packages are needed.
4. Keep notifications and private information off the shared screen. The recording should show the running program and relevant source files.

The paragraphs below are speaking notes. Pause while commands run and point to the actual output. Describe work you understand and actually completed.

## 1. Introduction — Anirudh

Show the README, then say:

“Hello, we are Anirudh Boosa and Saahib Gheewala, Team 13 for CSCE 4110 Algorithms. Our project is a Search and Sorting Toolkit. It compares Linear Search and Binary Search, plus Bubble, Selection, Insertion, Merge, and Quick Sort. We measure comparisons, swaps, and data moves instead of elapsed time, which makes the results repeatable across computers.”

## 2. Run the toolkit and explain search — Anirudh

Run:

```bash
python3 main.py --demo --size 1000 --pattern random --seed 4110 --target -1
```

Say:

“This command generates 1,000 integers using seed 4110. Every sorting algorithm receives an independent copy of the same input. The program prints an input preview, operation counts, and a sorted-output preview.”

Point to the search results:

“The target is negative one, which is absent from our generated nonnegative dataset. Linear Search examines all 1,000 values. Binary Search uses 9 comparisons in this run. Binary Search requires sorted input, so our interface uses Merge Sort on a separate copy first. The displayed search comparison count excludes that preprocessing; it is not a total runtime comparison.”

Open `src/search_sort_toolkit/searching.py`:

“Linear Search scans sequentially and has O(n) worst-case time. Binary Search inspects a midpoint and halves the remaining search range, giving O(log n) worst-case probes on sorted input. Each probe counts as one logical three-way comparison. On unsorted inputs, the two reported indices refer to different arrangements: Linear Search uses the original array, while Binary Search uses the sorted copy.”

Optionally show a successful search on already sorted input:

```bash
python3 main.py --demo --size 10 --pattern sorted --target 5
```

Say:

“Here both algorithms find the value 5 at index 5. A missing target is reported as not found, rather than as an invalid index.”

## 3. Sorting design and input-order comparison — Saahib

Open `src/search_sort_toolkit/sorting.py`:

“Bubble Sort swaps adjacent out-of-order values and stops after an unchanged pass. Selection Sort repeatedly finds the smallest remaining value. Insertion Sort shifts larger values to insert the current key. Merge Sort merges sorted runs using an auxiliary array. Quick Sort partitions around the last value as pivot and uses an explicit stack to avoid Python recursion limits.”

Run:

```bash
python3 main.py --benchmark --sizes 1000 --pattern sorted --seed 4110
python3 main.py --benchmark --sizes 1000 --pattern random --seed 4110
```

Point to both tables:

“On sorted input, Bubble and Insertion Sort each use 999 comparisons. Selection Sort still uses 499,500. Quick Sort also uses 499,500 because a last-element pivot produces unbalanced partitions. Merge Sort uses 5,052. On our seeded random input, Merge Sort uses 8,737 comparisons and Quick Sort uses 10,532. The input arrangement clearly matters.”

“The elementary sorts have O(n squared) average or worst-case work. Merge Sort has O(n log n) worst-case time and O(n) auxiliary space. Quick Sort has O(n log n) average time but O(n squared) worst-case time. Our implementation processes the smaller partition immediately to keep the explicit stack logarithmic.”

“A swap between different positions counts as three moves. Moves include the data writes defined in the README. Loop conditions, index arithmetic, elapsed time, and allocation overhead are excluded.”

## 4. Testing, validation, and scaling — Anirudh

Run:

```bash
python3 main.py --check
python3 -m unittest discover -s tests -v
```

Say:

“The built-in suite passes 53 out of 53 checks. It covers empty, single-value, sorted, reverse-sorted, duplicate, and seeded random inputs, as well as search hits and misses. The full automated suite now passes 10 tests. The CLI regression tests cover invalid sizes, zero-size inputs, and corrupted sorting outputs. Checking order alone is insufficient: a sorted result could still have lost or duplicated an input value. Our live demo and benchmark now check preservation of all values as well.”

Run the invalid-input example:

```bash
python3 main.py --benchmark --sizes -1
```

Say:

“This invalid size produces a clear usage error and exit status 2 before algorithms run. This error is expected.”

Show `data/benchmark_results_random_seed4110.csv` or Table 4 in the report:

“At 10,000 values for this seed, Merge Sort uses 123,715 comparisons and Quick Sort uses 154,520, while Selection Sort uses 49,995,000. These are operation counts, not speedup measurements. The repository includes commands to regenerate every CSV table.”

## 5. Contributions and conclusion — both

Anirudh:

“My work covered Linear Search, Binary Search, benchmarking, testing methodology, and results analysis. For this demonstration I presented program execution, searching, and validation.”

Saahib should state his actual completed modules and report work in his own words, consistent with the contribution table in the report. The existing table lists sorting algorithms, input validation, integration, and design and complexity analysis; verify those claims before recording.

Saahib:

“One limitation is the deterministic last-element pivot in Quick Sort. A future improvement would be randomized or median-of-three pivot selection. We could also add runtime and memory measurements.”

Anirudh:

“Our public repository contains the source, reproducible examples, tests, CSV results, and final report. Thank you.”

## Finish and upload

1. Stop the recording and allow the recording software to finish saving or converting the file.
2. Play the saved video. Check that both voices, screen text, and the complete demonstration are present.
3. Upload to YouTube or another video-sharing platform supporting public access. Use Public access to match the supplied requirement.
4. Wait for processing to finish. Open the exact watch URL in a signed-out private browser window and play it.
5. Paste that URL into the Canvas submission. A local video path, Zoom invitation, or editing/dashboard link is not a public demonstration URL.
