"""Lesson 12: File handling.

All files are created in an 'output' folder next to this script.
"""

import csv
import json
from pathlib import Path

OUT = Path(__file__).parent / "output"
OUT.mkdir(exist_ok=True)

# ---- Text files ----
shopping = OUT / "shopping.txt"
with open(shopping, "w", encoding="utf-8") as f:       # "w" = overwrite
    for item in ["Milk", "Bread", "Eggs"]:
        f.write(item + "\n")
with open(shopping, "a", encoding="utf-8") as f:       # "a" = append
    for item in ["Rice", "Dal", "Tea"]:
        f.write(item + "\n")

with open(shopping, encoding="utf-8") as f:
    items = f.read().splitlines()
print("Shopping list:", items)

# ---- CSV: write and read ----
students_csv = OUT / "students.csv"
rows = [
    ["name", "maths", "science", "english"],
    ["Aarav", 40, 35, 79],
    ["Diya", 59, 52, 52],
    ["Kabir", 45, 82, 51],
]
with open(students_csv, "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(rows)

results = []
with open(students_csv, newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        total = int(row["maths"]) + int(row["science"]) + int(row["english"])
        results.append({"name": row["name"], "total": total, "topper": total >= 160})
        print(f"{row['name']}: total = {total}")

with open(OUT / "results.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "total", "topper"])
    writer.writeheader()
    writer.writerows(results)

# ---- JSON ----
settings = {"username": "vivek", "theme": "dark", "font_size": 14, "languages": ["Python", "SQL"]}
with open(OUT / "settings.json", "w", encoding="utf-8") as f:
    json.dump(settings, f, indent=4)
with open(OUT / "settings.json", encoding="utf-8") as f:
    loaded = json.load(f)
print("Theme from JSON:", loaded["theme"])

# ---- pathlib ----
summary = OUT / "summary.txt"
summary.write_text("Total sales: 17,42,600\n", encoding="utf-8")
print(summary.read_text(encoding="utf-8").strip(), "|", summary.name, summary.suffix)
print("Files created:", sorted(p.name for p in OUT.iterdir()))
