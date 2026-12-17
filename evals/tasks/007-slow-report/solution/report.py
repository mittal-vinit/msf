def unique_customers(orders):
    """Customer ids in the order they first appear."""
    return list(dict.fromkeys(order["customer_id"] for order in orders))


def revenue_by_customer(orders, customers):
    names = {c["id"]: c["name"] for c in customers}
    totals = {}
    for order in orders:
        totals[order["customer_id"]] = totals.get(order["customer_id"], 0) + order["amount"]
    rows = [(names[cid], total) for cid, total in totals.items()]
    return sorted(rows, key=lambda row: -row[1])
