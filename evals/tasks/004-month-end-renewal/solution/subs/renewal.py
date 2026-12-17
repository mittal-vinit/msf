import calendar
from datetime import date


def next_renewal(current: date) -> date:
    """The renewal date one month after current, clamped to the last day of a shorter month."""
    year, month = (current.year + 1, 1) if current.month == 12 else (current.year, current.month + 1)
    return date(year, month, min(current.day, calendar.monthrange(year, month)[1]))
