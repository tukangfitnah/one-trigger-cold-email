# SPDX-License-Identifier: 0BSD
"""One-Trigger Cold Email: write the reusable formula to entry.txt.

Standard library only, no network, no randomness: every run writes the
exact same text, byte for byte.
"""

import os

# Intent: one real trigger earns the open; every bracket is filled once
# per prospect, then the same skeleton carries any product unchanged.
TEXT = """ONE-TRIGGER COLD EMAIL - fill each [bracket] once, reuse for any product.

SUBJECTS (pick 1):
1. [Company]'s [trigger], one idea
2. [pain] costing you [metric]?
3. How [Peer] cut [pain] [result]
4. [First name], who owns [pain]?
5. [Company]: [outcome] in [timeframe]

EMAIL:
Hi [First name] - saw [Company] [trigger: hired/launched/posted X]. Teams then usually feel [pain] before [metric] moves.
[Peer], a [size/type] team like yours, used [Product] to [outcome] [result] in [timeframe], with no [usual cost: extra hire/migration].
Worth a 12-min look Tue 10:30? Reply yes and I'll send a 3-line plan for [Company]. Reply no and I close the loop.
- [Your name], [Product]

FOLLOW-UP (day 3, same thread):
[First name], one thing I left out: [new proof/idea in one line]. If [pain] is still live at [Company], is 12 min Tue 10:30 worth it? If not, reply no and I close the loop.
- [Your name]

RULE: one trigger, one pain, one number. If a line fits every prospect, cut it."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        dst = os.path.join(out_dir, "entry.txt")
        with open(dst, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(TEXT)
    except OSError:
        dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(dst, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(TEXT)
    print(dst)


if __name__ == "__main__":
    main()
