import os

# The funniest one-line text from your cat at 3 A.M.:
# a tiny emergency report, ranked by cat priorities.
text = (
    "3am: hallway ghost handled, your face sat on, bowl bottom "
    "visible in one corner. protection costs one (1) breakfast."
)

assert 1 <= len(text) <= 120, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
