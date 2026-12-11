#!/usr/bin/env python3
"""Write the brutally honest restart popup line to the output directory."""

import os
from pathlib import Path

LINE = (
    "Restart required in 10 minutes: yes, we saw the unsaved thesis, 47 tabs "
    "and spreadsheet you swore you'd save 'in a second' — that second is up."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
