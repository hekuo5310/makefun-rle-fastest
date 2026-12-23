#!/usr/bin/env python3
"""Run-length encoding at regex speed.

The input is one line of lowercase letters and the answer is
each run as letter+count (aaabbc -> a3b2c1). A compiled
backreference pattern finds every maximal run inside the C
regex engine, so the Python side only formats one small string
per run instead of walking character by character; on long
lines that is the whole race. The line comes from the single
.in file the grader mounts (MAKEFUN_INPUT_DIR locally) and the
encoding goes to the matching .out file.
"""
import os
import re

RUN = re.compile(rb"(.)\1*")


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        line = fh.read().strip()
    parts = []
    append = parts.append
    for match in RUN.finditer(line):
        run = match.group()
        append(run[:1] + str(len(run)).encode())
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as fh:
        fh.write(b"".join(parts) + b"\n")


if __name__ == "__main__":
    main()
