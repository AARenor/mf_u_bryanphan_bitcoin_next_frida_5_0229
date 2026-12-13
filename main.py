"""Write one short Bitcoin price call for make.fun."""

import os
import sys
from pathlib import Path

TEXT = "Dec 18 close: $47,800. Quiet holiday week, thin books, so a modest buyer lifts it a little."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir_name = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir_name is None:
        output_dir_name = os.environ.get("OUTPUT_DIR", "/output")
    output_dir = Path(output_dir_name)
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
