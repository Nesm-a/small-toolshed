"""Count words, lines, and characters in a UTF-8 text file."""

from pathlib import Path
import sys


def count_text(text: str) -> dict[str, int]:
    """Return basic counts for text, with words split on whitespace."""
    return {
        "characters": len(text),
        "words": len(text.split()),
        "lines": len(text.splitlines()),
    }


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: python word_stats.py PATH", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"cannot read {path}: {exc}", file=sys.stderr)
        return 1
    counts = count_text(text)
    print(f"Characters: {counts['characters']}")
    print(f"Words: {counts['words']}")
    print(f"Lines: {counts['lines']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
