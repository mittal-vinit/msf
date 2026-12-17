from shop.pricing import apply_discount


def checkout_total(prices_cents, coupon_percent=0):
    subtotal = sum(prices_cents)
    return apply_discount(subtotal, coupon_percent) if coupon_percent else subtotal
