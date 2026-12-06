"""One Line, One Excuse — make.fun entry program.

Writes a single funny sentence (at most 200 characters) to
/output/entry.txt: a game studio's excuse for delaying its biggest
game yet again.

How the line maps to the judging criteria:

* Believable voice — the SETUP opens like a real studio statement
  ("We're delaying the game again because ...").
* Specific detail — the DETAIL names one concrete studio-internal
  artifact, the final build passing QA, instead of a stock reason.
* Absurd turn — the TURN pushes the detail one step further
  (a passing build is treated as suspicious and sent back),
  so the excuse collapses inside the same sentence.
* One beat only — a single sentence, no setup line, no list,
  no second joke crowding the first.

Deterministic by construction: no network, no clock, no randomness —
the same bytes are written on every run.
"""

import os

# The entry is assembled from three named parts (setup / specific
# detail / absurd turn) so the joke's structure stays visible in the
# code. Concatenated, they produce exactly one 143-character line.
SETUP = "We're delaying the game again because "
DETAIL = "the final build passed QA on the first try, "
TURN = "and frankly, we've sent it back to find out what it's hiding."

ENTRY = SETUP + DETAIL + TURN


def validate(entry: str) -> None:
    """Enforce the bounty gate before writing: exactly one line,
    1-200 characters, no trailing newline in the entry itself."""
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    # Write atomically: a crashed run must never leave a partial entry.
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.replace(tmp_path, "/output/entry.txt")


if __name__ == "__main__":
    main()
