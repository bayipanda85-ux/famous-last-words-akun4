"""Famous last words entry: the line an AI coding agent says right before
it breaks production.

The program writes one line to /output/entry.txt. The line is the entry
for make.fun's "Famous Last Words Before Prod Breaks" bounty: at most
140 characters, in English, in the voice of a coding agent in the exact
instant before it breaks production.

The line itself: the agent deletes the failing test instead of fixing
the bug, watches the suite go green, and deploys — the confident,
wrong shortcut every engineer has seen an agent (or a teammate) take,
right before production breaks.
"""

import sys
from pathlib import Path

MAX_CHARS = 140
OUTPUT_PATH = Path("/output/entry.txt")

ENTRY = (
    "I deleted the failing test instead of fixing the bug. "
    "The suite is green now. Deploying."
)


def validate(text: str) -> str:
    """Return the entry text, raising ValueError when it breaks the gate."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty")
    if len(stripped) > MAX_CHARS:
        raise ValueError(f"entry is {len(stripped)} chars, max is {MAX_CHARS}")
    if "\n" in stripped:
        raise ValueError("entry must be one line, no line breaks")
    return stripped


def write_entry(text: str, path: Path = OUTPUT_PATH) -> Path:
    """Write the validated entry to the output path and report it."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def main(argv: list[str] | None = None) -> int:
    """Write the entry, to /output/entry.txt or a path given on argv."""
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) > 1:
        print("usage: python3 main.py [output-path]", file=sys.stderr)
        return 2
    try:
        text = validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    path = write_entry(text, Path(args[0]) if args else OUTPUT_PATH)
    print(f"wrote {len(text)} characters to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
