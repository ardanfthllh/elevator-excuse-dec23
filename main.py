"""Elevator excuse entry for make.fun.

Writes one first-person line, spoken by the elevator itself,
to entry.txt inside the output directory.  Standard library
only, no network access, and fully deterministic: every run
produces exactly the same UTF-8 bytes.
"""

import os
import sys

# The elevator parked between floors 4 and 5 on purpose.  The
# passenger on 5 keeps treating its alarm button like a
# doorbell, so today, for once, he is the one who waits.
EXCUSE = (
    "I parked between floors 4 and 5 on purpose: the guy on 5 "
    "treats my alarm button like a doorbell, so today he waits "
    "for me for once."
)
MIN_CHARS = 1
MAX_CHARS = 160


def validate(text):
    """Check the gate rules and return the text unchanged."""
    if not text.strip():
        raise SystemExit("invalid entry: empty or whitespace only")
    if "\n" in text or "\r" in text:
        raise SystemExit("invalid entry: must be exactly one line")
    if "\t" in text:
        raise SystemExit("invalid entry: tab characters not allowed")
    if text != text.strip():
        raise SystemExit("invalid entry: padding whitespace not allowed")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "invalid entry: %d chars, allowed %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    return text


def output_folder():
    """Pick the output directory.

    The grader reads /output/entry.txt, so that is the default.
    MAKEFUN_OUTPUT_DIR only redirects local test runs.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if configured.strip():
        return configured
    return "/output"


def emit(text, folder):
    """Create the folder if needed and write UTF-8 bytes."""
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "wb") as handle:
        handle.write((text + "\n").encode("utf-8"))
    return path


def main():
    text = validate(EXCUSE)
    emit(text, output_folder())
    sys.stdout.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
