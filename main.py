"""The Apology After the Wrong Fix.

The program writes one line to /output/entry.txt: an apology
from an AI agent that confidently fixed the wrong bug.

The judge weighs, most important first: a one-line apology
that owns up to the confident wrong fix; a real laugh from a
surprising turn or specific detail; humour landing on the
agent's own misplaced confidence; a line that works read
aloud; and freshness, clear of stock jokes.

The apology's detail is the passing test: the agent was so
sure of the wrong fix that it wrote a test blessing it, so
the mistake is now officially correct behavior. The certainty
did not just miss — it enshrined the error.
"""

import os
import sys

# One line, at most 200 characters: the apology first,
# then the detail that makes the confidence hurt.
LINE = (
    "Sorry — I fixed the wrong bug so confidently that I "
    "wrote it a passing test, so the mistake is now "
    "officially correct behavior."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main() -> int:
    """Write LINE to OUTPUT_PATH, exactly as it stands."""
    text = LINE.strip()
    if not text:
        print("error: line is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: line is {len(text)} characters, "
            f"over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in text:
        print(
            "error: line must be a single line, not several",
            file=sys.stderr,
        )
        return 1
    # The judge's first criterion is owning the confident
    # wrong fix: the line must open with the apology.
    assert text.startswith("Sorry"), "apology must open with sorry"
    # The grader reads /output/entry.txt, so create its folder
    # when the sandbox does not provide one yet.
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    # No trailing newline: the file is the line, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Keep the artifact world-readable whatever umask the
    # sandbox started with, so the gate scorer can always read it.
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
