from datetime import date, timedelta


def next_renewal(current: date) -> date:
    """The renewal date one month after current."""
    return current + timedelta(days=30)
