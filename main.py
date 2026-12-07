#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes one line (at most 120 characters): the cat's honest review
of its human, room service rated like a hotel. The grader reads
entry.txt; the program refuses to write anything over the limit
rather than emit an invalid entry.
"""

import os

MAX_CHARS = 120

ENTRY = "Room service: five stars, lap heater included. The 3am hallway sprints and the locked bedroom door cost you one star."


def main():
    if not ENTRY.strip() or "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single non-empty line")
    if len(ENTRY) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(ENTRY)} characters, over the {MAX_CHARS} limit"
        )
    # The sandbox mounts the repository read-only at /bot: never write
    # beside the program there. The only writable location is
    # MAKEFUN_OUTPUT_DIR (/output in the sandbox). Locally (no env var,
    # no /output) write beside the program instead, for verification.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else None
    )
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    else:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
