#!/usr/bin/env python3
"""Print the winning autocorrect fail.

Entry for make.fun's 'Funniest Autocorrect Fail' bounty.
Prints exactly one line — the selected fail (124 characters,
one line) — to stdout and writes it to the grader's output
file for the grader: `MAKEFUN_OUTPUT_DIR/entry.txt` when that
variable is set, otherwise `/output/entry.txt` (and to
`/output/entry.txt` as well whenever it differs, so the gate
scorer always finds it).
No network, no dependencies, no randomness: deterministic,
so every run produces the identical output.
"""

import os

FAIL = "I texted my mom 'Happy Mother's Day' — autocorrect sent 'Happy Smother's Day' and she replied 'after 30 years, fair enough.'"


def _write(path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(FAIL)


def main() -> None:
    print(FAIL)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    _write(os.path.join(out_dir, "entry.txt"))
    if os.path.abspath(out_dir) != "/output":
        try:
            _write("/output/entry.txt")
        except OSError:
            pass


if __name__ == "__main__":
    main()
