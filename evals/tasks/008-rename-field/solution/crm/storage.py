import json
from dataclasses import asdict

from crm.models import Customer


def save(path, customers):
    with open(path, "w") as f:
        json.dump([asdict(c) for c in customers], f)


def load(path):
    with open(path) as f:
        rows = json.load(f)
    for row in rows:
        if "fullname" in row:  # files saved before the rename
            row["display_name"] = row.pop("fullname")
    return [Customer(**row) for row in rows]
