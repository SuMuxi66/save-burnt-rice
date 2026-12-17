import os

ENTRY = (
    "1. Off the heat, lid on, rest 5 minutes; never stir.\n"
    "2. Spoon the pale grains into a cold bowl, abandoning anything tan and the layer above the crust.\n"
    "3. Lay a slice of white bread on top, lid it 10 minutes to absorb smoke, discard bread, fluff with a fork."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
