def unique_customers(orders):
    """Customer ids in the order they first appear."""
    seen = []
    for order in orders:
        if order["customer_id"] not in seen:
            seen.append(order["customer_id"])
    return seen


def revenue_by_customer(orders, customers):
    rows = []
    for cid in unique_customers(orders):
        name = next(c["name"] for c in customers if c["id"] == cid)
        total = sum(o["amount"] for o in orders if o["customer_id"] == cid)
        rows.append((name, total))
    return sorted(rows, key=lambda row: -row[1])
