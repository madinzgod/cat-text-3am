import os

# The funniest one-line text from your cat at 3 A.M.:
# a tiny emergency report, ranked by cat priorities.
text = (
    "wake up. i screamed at the hallway, sat on your face, "
    "and can see my bowl's bottom in one corner. guess the emergency."
)

assert 1 <= len(text) <= 120, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
