# === Stage 29: Что требует внимания ===
# Project: RepairCafe
from datetime import date, timedelta


def is_overdue(record, today):
    """Return True if a repair record is past its due date."""
    if not record.get("due"):
        return False
    return record["due"] < today


def is_stuck(record):
    """Return True if a record has not progressed beyond intake."""
    return record.get("status") == "new"


def is_incomplete(record):
    """Return True if a repair record is missing required fields."""
    required = ("device", "fault", "master")
    return any(value is None or value == "" for value in record.get("details", {}).values())


def build_attention_report(records, today):
    """Summarize records that need attention.

    Returns a tuple with three lists:
        - overdue: records past their due date
        - stuck:   records that never left the 'new' status
        - incomplete: records missing required fields
    """
    overdue = [record for record in records if is_overdue(record, today)]
    stuck = [record for record in records if is_stuck(record)]
    incomplete = [record for record in records if is_incomplete(record)]
    return overdue, stuck, incomplete


def summarize_attention(records, today):
    """Print a human-readable attention summary."""
    overdue, stuck, incomplete = build_attention_report(records, today)

    print("Attention report")
    print("=" * 30)
    print(f"Overdue records: {len(overdue)}")
    for record in overdue:
        print(f"  - {record.get('id', '?')}: {record.get('device', '?')}")

    print(f"\nStuck records: {len(stuck)}")
    for record in stuck:
        print(f"  - {record.get('id', '?')}: {record.get('device', '?')}")

    print(f"\nIncomplete records: {len(incomplete)}")
    for record in incomplete:
        print(f"  - {record.get('id', '?')}: {record.get('device', '?')}")

    total = len(overdue) + len(stuck) + len(incomplete)
    print(f"\nTotal records needing attention: {total}")
