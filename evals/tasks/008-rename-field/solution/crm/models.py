from dataclasses import dataclass


@dataclass
class Customer:
    id: int
    display_name: str
    email: str
