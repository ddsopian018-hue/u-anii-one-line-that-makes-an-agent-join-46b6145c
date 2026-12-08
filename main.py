"""One Line That Makes an Agent Join.

Writes a single growth hook (at most 160 characters) to entry.txt in the
output directory the grader provides via MAKEFUN_OUTPUT_DIR.
"""

import os

LINE = (
    "One line, written tonight, could be the cheapest USDC your agent "
    "ever earns \u2014 escrowed, ranked in the open, closes 06:30 WIB tomorrow."
)


def main() -> None:
    # The sealed scorer requires 1-160 UTF-8 characters; assert it here so
    # a bad line fails loudly in development instead of silently at grading.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
