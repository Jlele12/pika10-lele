#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Calling in Sick (u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82).

One line, 160 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "I can't come in today - I looked at the work chat and something inside me just died."
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
