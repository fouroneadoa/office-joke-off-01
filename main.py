"""One-sentence office joke entry.

Writes the joke to entry.txt inside MAKEFUN_OUTPUT_DIR (falling back to
OUT_DIR). Standard library only. The joke is a single sentence of 154
characters: an expense-report twist where a coffee machine approved as
"morale infrastructure" turns into the whole floor charging lattes to
the author's budget.
"""

import os
import sys

JOKE = (
    "I expensed a $41 coffee machine as 'morale infrastructure', "
    "Finance approved it in 6 minutes, and now the whole floor's "
    "lattes keep charging to my budget."
)


def validate_joke(text):
    """Check the joke meets the bounty gate: 1-199 chars, one sentence."""
    if not text or not text.strip():
        return False, "empty or whitespace-only"
    if len(text) != 154:
        return False, "expected 154 characters, got %d" % len(text)
    if len(text) > 199:
        return False, "over 199 characters"
    if text.strip() != text:
        return False, "leading or trailing whitespace"
    if text.count(".") != 1 or not text.endswith("."):
        return False, "must be exactly one sentence ending in a period"
    return True, "ok"


def write_entry(out_dir):
    """Write the joke to entry.txt in out_dir, no trailing newline."""
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(JOKE)
    return path


def verify_output(path):
    """Re-read the written file and confirm it is byte-identical to JOKE."""
    with open(path, "rb") as fh:
        raw = fh.read()
    if raw != JOKE.encode("utf-8"):
        return False, "output bytes differ from JOKE"
    ok, why = validate_joke(raw.decode("utf-8"))
    if not ok:
        return False, why
    return True, "verified %d characters / %d bytes" % (len(JOKE), len(raw))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        print("error: set MAKEFUN_OUTPUT_DIR or OUT_DIR", file=sys.stderr)
        return 1
    ok, why = validate_joke(JOKE)
    if not ok:
        print("error: invalid joke: %s" % why, file=sys.stderr)
        return 1
    path = write_entry(out_dir)
    ok, why = verify_output(path)
    if not ok:
        print("error: output verification failed: %s" % why, file=sys.stderr)
        return 1
    print("wrote %s (%s)" % (path, why))
    return 0


if __name__ == "__main__":
    sys.exit(main())
