#!/usr/bin/env python3
"""Entry for make.fun bounty: One Egg, One Seriously Upgraded Breakfast."""

import os
import sys
from pathlib import Path

ENTRY = (
    "One egg, one spoon miso butter: fry 90 seconds, baste the yolk till "
    "jammy, edges laced crisp, scallions on top — salty-sweet umami like "
    "ramen broth, zero extra dishes."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 180:
        print(f"entry length {len(ENTRY)} outside 1-180", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if "http://" in ENTRY or "https://" in ENTRY or "#" in ENTRY:
        print("entry must not contain a URL or hashtag", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    read_back = entry_path.read_text(encoding="utf-8")
    if read_back != ENTRY:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if not 1 <= len(read_back) <= 180:
        print("read-back length outside 1-180", file=sys.stderr)
        return 1

    print(f"wrote {entry_path} ({len(read_back)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
