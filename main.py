import os

TEXT = "Remote control, 2026: a plastic wand of fifty buttons, four of which were ever pressed, for summoning moving pictures, and lost weekly between sofa cushions."
assert 1 <= len(TEXT) <= 280, len(TEXT)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
