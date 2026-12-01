"""Run the Search and Sorting Toolkit without installing a package."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from search_sort_toolkit.cli import main


if __name__ == "__main__":
    main()
