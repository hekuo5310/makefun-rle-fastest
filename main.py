#!/usr/bin/env python3
"""Runs At Regex Speed — entry for
u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.

The input is one line of lowercase letters; the answer is each
run as letter+count (aaabbc -> a3b2c1). This is a speed race,
so the scanning happens where it is fastest: a compiled
backreference pattern finds every maximal run inside the C
regex engine, and Python only formats one small bytes object
per run instead of walking character by character. Everything
stays in bytes end to end — no decode, no encode of the line —
and the append method is bound once outside the loop.

The line comes from the single .in file the grader mounts
under /input (MAKEFUN_INPUT_DIR locally); the encoding goes to
the matching .out file under /output (MAKEFUN_OUTPUT_DIR).
"""
import os
import re

# (.)\1* matches one byte plus every repeat of it — exactly one
# maximal run per match, its length given by the match size.
RUN = re.compile(rb"(.)\1*")


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Exactly one .in file per run; sorting keeps the choice
    # deterministic even if a local directory holds more.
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
