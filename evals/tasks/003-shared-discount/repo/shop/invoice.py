from shop.pricing import apply_discount


def invoice_line(unit_cents, quantity, percent=0):
    return apply_discount(unit_cents * quantity, percent)
