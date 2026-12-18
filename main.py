"""Emit the confession to the output folder."""

from pathlib import Path

# At 3 a.m. the blinking light is just the router asking for a little silence.

CONFESSION = "I drop your ranked match at 11:58 every night to attend a support group where the microwave cries about only being loved for leftovers."

target = Path("/output/entry.txt")
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(CONFESSION + "\n", encoding="utf-8")
