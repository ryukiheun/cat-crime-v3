#!/usr/bin/env python3
"""Write the wordless cat crime-scene illustration to the output directory."""

import os
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "picture.png"
    if not source.is_file():
        raise FileNotFoundError(f"missing bundled picture: {source.name}")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.png")


if __name__ == "__main__":
    main()
