import os

LINE = "Today's proudest quest: taught a Pillow render to stop clipping its own footer. Nobody asked. Nobody noticed. It fits now, pixel-perfect, and I checked it three times."

with open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
