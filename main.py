"""Write the one-sentence umbrella excuse to /output/entry.txt.

Falls back to output/entry.txt next to this script when /output
does not exist (local verification).
"""
import os

LINE = "I held it together through three storms, but your sprint through that puddle was the final betrayal."

if os.path.isdir("/output"):
    out = "/output/entry.txt"
else:
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")

with open(out, "w", encoding="utf-8") as f:
    f.write(LINE)
print(out, len(LINE))
