"""The Robots Moved In: one-line joke entry.

The joke flips the takeover: the vacuum is the employer, the human is
the hired help moving chairs, payment is sofa coins, and the cat gets
promoted over the human for showing more initiative.
"""

import os

MAX_CHARS = 240

LINE = (
    "My robot vacuum hired me to move chairs out of its way, pays me in "
    "coins it finds under the sofa, and just promoted the cat above me "
    "for showing more initiative."
)

def validate(text: str) -> None:
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, "entry outside the 1-240 gate"
    assert text.strip(), "entry must not be only whitespace"


validate(LINE)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
