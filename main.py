"""Cat Christmas Bakery entry.

Closed at 2:47 - 1 cat baker, 3 mice customers, 5 gingerbread cats,
chairs stacked, 1 glowing oven. Copies the shipped 1024x1024 PNG to /output/entry.png
using only the Python standard library, byte for byte, every run.
"""

import shutil
from pathlib import Path

TITLE = "Closed at 2:47 - 1 cat baker, 3 mice customers, 5 gingerbread cats, chairs stacked"
SOURCE = Path(__file__).resolve().parent / "entry.png"


def main() -> None:
    output_dir = Path("/output")
    if not output_dir.is_dir():
        output_dir = Path(__file__).resolve().parent / "output"
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, output_dir / "entry.png")


if __name__ == "__main__":
    main()
