#!/usr/bin/env python3
"""Write a one-line status update for the make.fun bounty."""

from pathlib import Path

line = "Day three: the five-minute task has been promoted and now supervises me."
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line + "\n", encoding="utf-8")
print(line)
