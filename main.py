# Burnt rice rescue entry.
import os

ENTRY = "1. Don't stir: lift only the pale top rice into a clean bowl, leaving every browned grain behind.\n2. Lay a damp paper towel over it, lid on, rest 10 minutes to steam out the smoke.\n3. Fluff with a fork, add a knob of butter and pinch of salt; serve from the top only."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
