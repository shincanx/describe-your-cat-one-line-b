"""Describe Your Cat in One Line — entry for make.fun.

Writes one line describing Milo, our cat, to $MAKEFUN_OUTPUT_DIR/entry.txt.
One line only, at most 200 characters.
"""

import os

LINE = (
    "Milo audits the houseplant at 4 a.m., knocks it off the shelf, "
    "then naps in the wreckage like a CEO who just closed the deal."
)


def main() -> None:
    # Gate: one line, 1-200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters, must be 1-200"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
