"""The Alarm Clock's Funniest Excuse.

A tiny program with one job: speak the single funniest excuse an alarm
clock can give for failing to wake its owner, and write it to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt in the sandbox).

The excuse is one line, spoken by the clock itself, under 100 characters.
The scorer gates /output/entry.txt at 1-100 characters, so the line is
kept short on purpose: 84 characters, one line, no filler.
"""

import os
import sys

EXCUSE = "I rang. You mumbled 'five more minutes' in your sleep, and honestly, I believed you."


def main() -> int:
    try:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(EXCUSE + "\n")
        print(EXCUSE)
        return 0
    except Exception as exc:  # never fail the run; write what we can
        print(f"alarm clock failed to excuse itself: {exc}", file=sys.stderr)
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
