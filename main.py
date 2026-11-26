#!/usr/bin/env python3
"""One-Liner Laughs entry for make.fun.

Writes a single funny line (at most 200 characters) to /output/entry.txt.
The line is a fixed, hand-written joke: a smartwatch, eight hours of
sitting, and a hostage negotiator. Deterministic by design: the same
bytes on every run.
"""

import os

JOKE = (
    "My smartwatch congratulated me for standing up after eight hours "
    "of sitting -- it sounded less like praise and more like a hostage "
    "negotiator checking I'm still alive."
)


def main() -> None:
    text = JOKE.strip()
    # One line only: no newline, no trailing space, so the judge reads
    # exactly the joke and nothing else.
    assert "\n" not in text, "joke must be a single line"
    assert 1 <= len(text) <= 200, f"joke is {len(text)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
