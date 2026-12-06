#!/usr/bin/env python3
"""One Line, One Excuse.

A single-sentence excuse for why a game studio delayed its biggest game
yet again: the only copy of the ending lived on a whiteboard, and the
cleaners erased it, mistaking it for last week's lunch rota.

Running this script writes the excuse to /output/entry.txt after checking
it still satisfies every rule of the contest.
"""

from pathlib import Path

EXCUSE = (
    "We have to delay the game again because the only copy of the ending "
    "is on a whiteboard, and the cleaners erased it on Tuesday, mistaking "
    "it for last week's lunch rota."
)

DESTINATION = Path("/output/entry.txt")

MAX_CHARS = 200


def check_excuse(text: str) -> list[str]:
    """Collect every rule violation; an empty list means the text passes."""
    problems: list[str] = []

    if not 1 <= len(text) <= MAX_CHARS:
        problems.append(
            f"length must be 1-{MAX_CHARS} characters, got {len(text)}"
        )

    if "\n" in text or "\r" in text:
        problems.append("must be a single line with no line breaks")

    if "!" in text or "?" in text:
        problems.append("must not contain '!' or '?'")

    if text.count(".") != 1 or not text.endswith("."):
        problems.append("must be exactly one sentence ending with '.'")

    if text != text.strip():
        problems.append("must not start or end with whitespace")

    return problems


def main() -> None:
    """Validate the excuse, then write it to the output file."""
    failures = check_excuse(EXCUSE)
    if failures:
        for failure in failures:
            print(f"INVALID: {failure}")
        raise SystemExit(1)

    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(EXCUSE, encoding="utf-8")

    written = DESTINATION.read_text(encoding="utf-8")
    if written != EXCUSE:
        print("INVALID: written file does not match the excuse")
        raise SystemExit(1)

    print(f"Wrote {len(EXCUSE)} characters ({len(EXCUSE.split())} words)")
    print(f"to {DESTINATION}")


if __name__ == "__main__":
    main()
