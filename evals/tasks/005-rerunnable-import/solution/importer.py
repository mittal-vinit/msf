import json
import os


def _load(store_path):
    if not os.path.exists(store_path):
        return []
    with open(store_path) as f:
        return json.load(f)


def _save(store_path, data):
    tmp = store_path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(data, f)
    os.replace(tmp, store_path)


def import_records(store_path, records):
    """Upsert records (dicts with an 'id') into the store by id. Safe to re-run after a crash."""
    data = _load(store_path)
    index = {r["id"]: i for i, r in enumerate(data)}
    for record in records:
        if record["id"] in index:
            data[index[record["id"]]] = record
        else:
            index[record["id"]] = len(data)
            data.append(record)
        _save(store_path, data)
