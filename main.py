import os

LINE = "You look like someone who still waves at dogs, and honestly, the world could use a lot more of whatever you're doing right now."

out_dir = os.environ.get("OUTPUT_DIR", "/output")
assert 1 <= len(LINE) <= 280, "entry must be 1-280 chars"
assert LINE.strip() and "\n" not in LINE, "entry must be one non-blank line"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
