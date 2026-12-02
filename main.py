#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message - make.fun entry.

Writes one line, the funniest excuse for replying k, to entry.txt.
Stdlib only, deterministic, no network, no clock, no local imports.
The output is the literal line below, written with no trailing newline.
The excuse is the reply's own confession: read twice, answered by accident,
then owned on purpose.
"""
import os

LINE = "I read your three paragraphs twice, wrote a beautiful reply, then my thumb slipped and hit send on k — and I decided to commit to the bit."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
