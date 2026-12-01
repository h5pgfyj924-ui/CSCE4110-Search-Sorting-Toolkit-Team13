"""Five comparison sorts with transparent comparisons, swaps, and moves."""

from collections.abc import Callable

from .models import SortStats


def bubble_sort(values: list[int]) -> SortStats:
    """Sort in place with an early-exit check; swaps count as three moves."""
    comparisons = swaps = moves = 0
    end = len(values)
    while end > 1:
        changed = False
        for index in range(1, end):
            comparisons += 1
            if values[index - 1] > values[index]:
                values[index - 1], values[index] = values[index], values[index - 1]
                swaps += 1
                moves += 3
                changed = True
        if not changed:
            break
        end -= 1
    return SortStats("Bubble Sort", comparisons, swaps, moves)


def selection_sort(values: list[int]) -> SortStats:
    """Sort in place by repeatedly selecting the smallest remaining value."""
    comparisons = swaps = moves = 0
    for start in range(len(values) - 1):
        smallest = start
        for index in range(start + 1, len(values)):
            comparisons += 1
            if values[index] < values[smallest]:
                smallest = index
        if smallest != start:
            values[start], values[smallest] = values[smallest], values[start]
            swaps += 1
            moves += 3
    return SortStats("Selection Sort", comparisons, swaps, moves)


def insertion_sort(values: list[int]) -> SortStats:
    """Sort in place by shifting larger values to the right."""
    comparisons = moves = 0
    for index in range(1, len(values)):
        key = values[index]
        position = index
        while position > 0:
            comparisons += 1
            if values[position - 1] <= key:
                break
            values[position] = values[position - 1]
            moves += 1
            position -= 1
        if position != index:
            values[position] = key
            moves += 1
    return SortStats("Insertion Sort", comparisons, 0, moves)


def merge_sort(values: list[int]) -> SortStats:
    """Stable bottom-up merge sort; counts each auxiliary/output assignment."""
    size = len(values)
    if size < 2:
        return SortStats("Merge Sort", 0, 0, 0)

    source = values
    destination = [0] * size
    comparisons = moves = 0
    width = 1

    while width < size:
        start = 0
        while start < size:
            middle = min(start + width, size)
            end = min(start + 2 * width, size)
            left = start
            right = middle
            output = start

            while left < middle and right < end:
                comparisons += 1
                if source[left] <= source[right]:
                    destination[output] = source[left]
                    left += 1
                else:
                    destination[output] = source[right]
                    right += 1
                output += 1
                moves += 1

            while left < middle:
                destination[output] = source[left]
                left += 1
                output += 1
                moves += 1

            while right < end:
                destination[output] = source[right]
                right += 1
                output += 1
                moves += 1

            start = end

        source, destination = destination, source
        width *= 2

    if source is not values:
        values[:] = source
        moves += size

    return SortStats("Merge Sort", comparisons, 0, moves)


def quick_sort(values: list[int]) -> SortStats:
    """Iterative Lomuto quicksort using the last item as each pivot.

    The explicit stack avoids Python recursion limits. This pivot rule can
    still produce quadratic work on already ordered or reverse-ordered data.
    """
    comparisons = swaps = moves = 0
    if len(values) < 2:
        return SortStats("Quick Sort", comparisons, swaps, moves)

    stack = [(0, len(values) - 1)]
    while stack:
        low, high = stack.pop()
        while low < high:
            pivot = values[high]
            boundary = low
            for current in range(low, high):
                comparisons += 1
                if values[current] <= pivot:
                    if boundary != current:
                        values[boundary], values[current] = values[current], values[boundary]
                        swaps += 1
                        moves += 3
                    boundary += 1

            if boundary != high:
                values[boundary], values[high] = values[high], values[boundary]
                swaps += 1
                moves += 3

            left = (low, boundary - 1)
            right = (boundary + 1, high)
            left_size = left[1] - left[0] + 1
            right_size = right[1] - right[0] + 1

            # Process the smaller partition immediately, keeping explicit
            # auxiliary stack depth logarithmic even for skewed partitions.
            if left_size < right_size:
                if right_size > 1:
                    stack.append(right)
                low, high = left
            else:
                if left_size > 1:
                    stack.append(left)
                low, high = right

    return SortStats("Quick Sort", comparisons, swaps, moves)


SortFunction = Callable[[list[int]], SortStats]
SORTS: dict[str, SortFunction] = {
    "Bubble Sort": bubble_sort,
    "Selection Sort": selection_sort,
    "Insertion Sort": insertion_sort,
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort,
}
