# Team 13 Demonstration Script

Target length: about four minutes. Each team member should present a meaningful segment.

## Before recording

Open a terminal in the repository folder and confirm Python 3.10 or later is available. Run `python3 main.py --check` and `python3 -m unittest discover -s tests -v`. Record the live program rather than slides alone.

## Segment 1 Anirudh Boosa

Introduce the project and team. Run:

```bash
python3 main.py --demo --size 1000 --pattern random --seed 4110 --target -1
```

Explain the terminal menu, repeatable dataset generation, the identical input copy used for each sort, and the search counts. Point out that Linear Search checks all 1,000 values for a missing target while Binary Search uses a sorted copy and needs far fewer probes. Mention that sorting that copy is preprocessing and is not included in the search comparison count.

## Segment 2 Saahib Gheewala

Explain Bubble, Selection, Insertion, Merge, and Quick Sort. Show the comparison, swap, and move columns. Explain that the Quick Sort implementation uses the last item as pivot and may perform quadratic work on ordered input. Run the following two commands to show this case:

```bash
python3 main.py --benchmark --sizes 1000 --pattern sorted --seed 4110
python3 main.py --benchmark --sizes 1000 --pattern random --seed 4110
```

Compare Quick Sort and Selection Sort counts on the sorted input with their counts on the seeded random input. Explain that Merge Sort remains O(n log n) in comparison count but uses extra storage.

## Segment 3 Joint validation and close

Run `python3 main.py --check`. Show the passing correctness count, then point to the tests and the result CSV files in `data/`. Close by describing one limitation and one improvement, such as adding randomized pivot selection to Quick Sort.

## Upload check

Upload the finished video to a public video-sharing page. Open the URL in a private browser window to confirm it works without signing in, then add that URL to the Canvas submission text. This script is a recording plan; it is not a video file or a hosted video link.
