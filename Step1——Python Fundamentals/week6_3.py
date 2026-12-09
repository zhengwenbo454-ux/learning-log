import csv

headers = ["name", "score"]
rows = [
    {"name": "Alice", "score": 90},
    {"name": "Bob", "score": 85},
]
with open("score.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=headers)
    writer.writeheader()
    writer.writerows(rows)

with open("score.csv", "r", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row)
