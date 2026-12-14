"""Write the product-photo prompt formula for the make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = (
    "[PRODUCT] on [SURFACE], one softbox at 45°, 100mm, f/11. "
    "Example: brass key on white marble. Every setting above is for the shadow. "
    "The key only sets its length."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    destination = Path(out_dir)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
