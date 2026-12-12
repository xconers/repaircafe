# === Stage 54: Ближайшая неделя ===
# Project: RepairCafe
from collections import defaultdict


def build_part_schedule(parts, days=7):
    """Group parts needing repair by day for the next `days` days.

    Args:
        parts: iterable of dicts with keys 'part', 'date' (YYYY-MM-DD),
               'description'.
        days: number of upcoming days to plan (default 7).

    Returns:
        list of dicts, one per day, sorted by date, each with keys
        'day' (int), 'date' (str), 'items' (list of part dicts).
    """
    today = _today()
    grouped = defaultdict(list)
    for part in parts:
        try:
            day_offset = (_day_number(part["date"]) - _day_number(today)) // 1
        except (KeyError, ValueError, TypeError):
            continue
        if 0 <= day_offset < days:
            grouped[day_offset].append(part)

    schedule = []
    for offset in sorted(grouped):
        date = _add_days(today, offset)
        schedule.append({
            "day": offset + 1,
            "date": date,
            "items": grouped[offset],
        })
    return schedule


def _today():
    from datetime import date
    return date.today()


def _day_number(date_str):
    from datetime import date
    return date.fromisoformat(date_str).toordinal()


def _add_days(today, offset):
    from datetime import timedelta
    return (today + timedelta(days=offset)).isoformat()
