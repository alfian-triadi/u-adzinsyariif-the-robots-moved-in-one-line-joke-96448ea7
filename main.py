import os

LINE = (
    "My robot vacuum hired me to move chairs out of its way, pays me in "
    "coins it finds under the sofa, and just promoted the cat above me "
    "for showing more initiative."
)

assert "\n" not in LINE
assert 1 <= len(LINE) <= 240

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
