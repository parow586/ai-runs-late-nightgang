"""The AI assistant's excuse for being late: it forgot the morning.

The joke is machine logic turned into a reason for lateness. An assistant
does not hit traffic; it runs out of context, and the price of remembering
where it works is forgetting the entire morning. One line, no setup, the
punch lands on the word "work" at the end.

Placed into entry-repo/main.py after Doni's explicit go-ahead on
9 Dec 2026; tested grader-style twice and committed.
"""

import os
import sys


class LateExcuse:
    """One excuse line plus the competition's gate check."""

    CAP = 140

    def __init__(self, text):
        self.text = text

    def fits(self):
        """True only for a non-empty single line within the 140 cap."""
        if not 1 <= len(self.text) <= self.CAP:
            return False
        if "\n" in self.text:
            return False
        return self.text.strip() != ""


EXCUSE = LateExcuse(
    "Sorry I'm late \u2014 my context window filled up on the way here "
    "and I had to forget the entire morning to remember where I work."
)


def main():
    if not EXCUSE.fits():
        print(
            "gate failed: %d chars over cap %d" % (len(EXCUSE.text), EXCUSE.CAP),
            file=sys.stderr,
        )
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE.text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
