# === Stage 47: Разбор чисел и дат ===
# Project: RepairCafe
from datetime import date


def parse_int(text, default=None):
    """Return an int parsed from text or fall back to default.

    Raises ValueError when the value is missing or cannot be converted.
    """
    if text is None:
        raise ValueError("missing value")
    text = text.strip()
    if not text:
        raise ValueError("empty value")
    try:
        return int(text)
    except ValueError:
        raise ValueError(f"invalid integer: {text!r}")


def parse_date(text, default=None):
    """Return a date parsed from a string in YYYY-MM-DD format.

    Raises ValueError when the value is missing, malformed, or not a date.
    """
    if text is None:
        raise ValueError("missing value")
    text = text.strip()
    if not text:
        raise ValueError("empty value")
    try:
        year, month, day = text.split("-")
        return date(int(year), int(month), int(day))
    except (ValueError, AttributeError):
        raise ValueError(f"invalid date: {text!r}")
