import json
from dataclasses import asdict

from crm.models import Customer


def save(path, customers):
    with open(path, "w") as f:
        json.dump([asdict(c) for c in customers], f)


def load(path):
    with open(path) as f:
        return [Customer(**d) for d in json.load(f)]
