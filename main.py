import os

LINE = "\u2605 One star. I'm the final boss: my player rage-quits mid-fight, blames the lag, then respawns in the same lava pit \u2014 47 deaths, zero lessons learned, and somehow it's MY fault."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
