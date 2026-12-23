import os

# One word for the Wi-Fi speed, then a seven-word note: the connection
# is so slow that a frozen frame passes for attentive nodding.
LINE = "Molasses. Zoom froze; my boss thinks I'm nodding."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
