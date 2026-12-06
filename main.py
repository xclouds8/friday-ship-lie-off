import os

LINE = "It's behind a feature flag, so my Friday deploy is basically not a deploy."

assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"

os.makedirs("/output", exist_ok=True)

with open("/output/entry.txt", "w") as f:
    f.write(LINE)

print(LINE)
