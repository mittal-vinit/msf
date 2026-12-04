"""Shipping rates by parcel weight, from the published rate card.

Rate card: up to and including 1 kg: 4.50; up to and including 5 kg: 7.00;
up to and including 20 kg: 12.00; above 20 kg: 12.00 plus 0.50 per started kg over 20.
"""
import math


def shipping_cost(weight_kg: float) -> float:
    if weight_kg <= 0:
        raise ValueError("weight must be positive")
    if weight_kg <= 1:
        return 4.50
    if weight_kg <= 5:
        return 7.00
    if weight_kg <= 20:
        return 12.00
    return 12.00 + 0.50 * math.ceil(weight_kg - 20)
