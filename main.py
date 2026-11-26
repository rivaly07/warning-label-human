"""Warning Label for Humans: One Line, Big Laugh.

Writes one line of comedy to $OUTPUT_DIR/entry.txt (default /output, the
harness path). The line is fixed; this program only ships it.
"""

import os
import sys

ENTRY = (
    "WARNING: Contains opinions not supported by the manual, "
    "the evidence, or the twelve tabs it refuses to close."
)

DEFAULT_LIMIT = 160


class GateError(Exception):
    """The line failed the gate, so nothing may be written."""


def check_entry(entry: str, limit: int) -> str:
    """Return entry if it passes the gate, else raise GateError.

    Length is counted in characters, not bytes, so multi-byte text cannot
    sneak past the limit.
    """
    if not entry:
        raise GateError("entry is empty")
    if not entry.strip():
        raise GateError("entry is only white space")
    length = len(entry)
    if length > limit:
        raise GateError(f"entry is {length} characters, limit is {limit}")
    return entry


def write_entry(output_dir: str) -> str:
    """Write ENTRY + newline as UTF-8 into output_dir/entry.txt, return the path."""
    limit = int(os.environ.get("LIMIT") or DEFAULT_LIMIT)
    check_entry(ENTRY, limit)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return path


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    try:
        path = write_entry(output_dir)
    except GateError as exc:
        print(f"error: refusing to write entry.txt: {exc}", file=sys.stderr)
        raise SystemExit(1)
    print(path)


if __name__ == "__main__":
    main()
