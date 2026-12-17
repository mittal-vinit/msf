"""Money is in integer cents everywhere."""


def apply_discount(amount_cents, percent):
    """Return amount_cents after a percent discount."""
    return amount_cents - amount_cents * percent // 100
