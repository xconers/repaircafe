# === Stage 53: Повторяющиеся напоминания ===
# Project: RepairCafe
from datetime import datetime, timedelta


def parse_frequency(frequency):
    if frequency == "daily":
        return "daily", 1
    if frequency == "weekly":
        return "weekly", 7
    if frequency == "monthly":
        return "monthly", 1
    raise ValueError("Unknown frequency: {}".format(frequency))


def add_months(date, months):
    month_index = date.month - 1 + months
    year = date.year + month_index // 12
    month = month_index % 12 + 1
    day = min(date.day, calendar.monthrange(year, month)[1])
    return date.replace(year=year, month=month, day=day)


def next_occurrence(date, frequency):
    days, count = parse_frequency(frequency)
    if days == 1:
        return date + timedelta(days=days)
    if days == 7:
        return date + timedelta(days=days * count)
    return add_months(date, count)


if __name__ == "__main__":
    base = datetime(2024, 1, 31)
    print(next_occurrence(base, "daily"))
    print(next_occurrence(base, "weekly"))
    print(next_occurrence(base, "monthly"))
