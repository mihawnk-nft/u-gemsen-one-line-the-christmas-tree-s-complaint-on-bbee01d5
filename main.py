"""One Line: The Christmas Tree's Complaint on Christmas Morning.

make.fun entry: writes one line (at most 200 characters), spoken by the
Christmas tree itself on Christmas morning, to /output/entry.txt.
Pure Python stdlib, no network, fully deterministic.

The line is built for the published judge brief, in its order:
on-subject complaint (crooked star, blinking lights, a named ornament),
a tired tree's voice (one tired branch, a demand before anything else),
one concrete grievance (the empty water bowl, held since December 1st),
and a twist saved for the last words (the cat got there first).
"""

import os

LINE = (
    "I've held your crooked star, blinking lights and Grandma's glass "
    "pickle on one tired branch since December 1st, water bowl empty "
    "\u2014 this morning, water first; the cat already unwrapped me."
)

DST = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main():
    if not (1 <= len(LINE) <= 200):
        raise ValueError("line must be 1-200 characters, got %d" % len(LINE))
    if "\n" in LINE.strip():
        raise ValueError("line must be a single line")
    parent = os.path.dirname(DST)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(DST, "w", encoding="utf-8") as f:
        f.write(LINE)
    print("wrote %s (%d chars)" % (DST, len(LINE)))


if __name__ == "__main__":
    main()
