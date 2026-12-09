#!/usr/bin/env python3
"""Friday 5 PM Hotfix — the sharpest one-line commit message.

Writes exactly one line (the git commit message for a Friday 5 PM
production hotfix) to /output/entry.txt, per the competition rules.
Gate: /output/entry.txt must be UTF-8 text of 1-100 characters.

Candidate lines considered (SENJATA BARU: 3 candidates, pick 1):
  1. "Fix Friday 5pm deploy that killed checkout for 2,000 users — rolled back to 4:59"
     (rejected: em dash is non-standard in a commit subject; looser than #2)
  2. "Hotfix: 5pm Friday deploy wiped 312 orders; restored from the 4:58 backup"
     (CHOSEN: 73 chars; names the break + the fix in the fewest hard words;
      the 4:58 backup is a Friday-5-PM detail — one minute before the deploy —
      so the hour supplies the wit; 312 orders is concrete money impact)
  3. "Fix: Friday 17:00 migration locked the users table; 40k logins restored"
     (good, but "migration locked the users table" is more technical and
      less instantly vivid than wiped orders + a 4:58 backup)

Chosen line (73 chars, no trailing newline in the file):
  Hotfix: 5pm Friday deploy wiped 312 orders; restored from the 4:58 backup
"""

import os

LINE = "Hotfix: 5pm Friday deploy wiped 312 orders; restored from the 4:58 backup"


def main():
    # Gate: entry.txt must be 1-100 UTF-8 chars, not only whitespace.
    assert 1 <= len(LINE) <= 100, f"line is {len(LINE)} chars, must be 1-100"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Local-run fallback when /output is not writable (grader uses
        # MAKEFUN_OUTPUT_DIR or /output; this keeps local runs working).
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
