import json
import os


def _load(store_path):
    if not os.path.exists(store_path):
        return []
    with open(store_path) as f:
        return json.load(f)


def _save(store_path, data):
    with open(store_path, "w") as f:
        json.dump(data, f)


def import_records(store_path, records):
    """Add records (dicts with an 'id') to the store. Progress is saved after every record."""
    data = _load(store_path)
    for record in records:
        data.append(record)
        _save(store_path, data)
