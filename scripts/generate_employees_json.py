"""Convert the repository employees.csv file into the service JSON store."""

import csv
import json
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]


def generate_employees_json() -> int:
    """Create data/employees.json and return the number of rows written."""
    source = ROOT_DIR / "employees.csv"
    destination = ROOT_DIR / "data" / "employees.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    with source.open(encoding="utf-8", newline="") as csv_file:
        rows = list(csv.DictReader(csv_file))
    for row in rows:
        row["id"] = int(row["id"])
        row["salary"] = int(row["salary"])
    destination.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
    return len(rows)


if __name__ == "__main__":
    print(f"Generated JSON for {generate_employees_json()} employees")
