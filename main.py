"""Copy the bundled JPEG unchanged to entry.png, as the image gate permits."""

import os
from pathlib import Path
import shutil
import sys


def main():
    root = Path(__file__).resolve().parent
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.png"
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(root / "dog.jpg", destination)
    except OSError as error:
        print(f"Failed to write portrait to {destination}: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
