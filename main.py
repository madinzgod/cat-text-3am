import os

# The funniest one-line text from your cat at 3 A.M.:
# a tiny emergency report, ranked by cat priorities.
text = (
    "emergency: the hallway made a noise, so i sat on your face "
    "to protect you. protection costs one (1) breakfast. now."
)

assert 1 <= len(text) <= 120, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
