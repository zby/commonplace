"""Print the source-text SHA-256 used by connect reports."""

from __future__ import annotations

import argparse
from collections.abc import Sequence
from pathlib import Path

from commonplace.lib.review_workflows.results import source_sha256


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="UTF-8 Markdown file to hash")
    args = parser.parse_args(argv)
    try:
        text = args.path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        parser.exit(1, f"{parser.prog}: cannot read {args.path}: {error}\n")
    print(source_sha256(text))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
