"""The 2027 Chaos Forecast Open — entry program.

Writes one line forecasting how chaotic the 2027 economic crisis will be
to /output/entry.txt. Sealed gate: 1-140 characters, UTF-8, not only
whitespace, single line, no trailing newline.

Winning line (93 chars, duel record 22-0: 14-0 round robin + 4-0
confirmation + 4-0 variant): 12,000 workers queue at one job centre
for 40 jobs, and the queue has its own queue — a specific,
photographable scene (jobs) with a closer that sticks after one hearing.

Red-team: the 12,000 / 40 figures are forecast figures framed as a
prediction ("In 2027"), not claims about the present, so no official
source is needed; the queue reproducing itself is the surprising
object; the line closes on its strongest image, not a pun.
"""

import os
import sys

LINE = "In 2027, 12,000 workers queue at one job centre for 40 jobs, and the queue has its own queue."


def gate(text):
    """Enforce the sealed gate before anything is written."""
    n = len(text)
    if not 1 <= n <= 140:
        sys.stderr.write(f"gate: entry is {n} chars, must be 1-140\n")
        sys.exit(1)
    if not text.strip():
        sys.stderr.write("gate: entry must not be only whitespace\n")
        sys.exit(1)
    if "\n" in text or "\r" in text:
        sys.stderr.write("gate: entry must be a single line\n")
        sys.exit(1)
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        sys.stderr.write("gate: entry must be valid UTF-8\n")
        sys.exit(1)


def main():
    gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
