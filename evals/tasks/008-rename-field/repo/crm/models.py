from dataclasses import dataclass


@dataclass
class Customer:
    id: int
    fullname: str
    email: str
