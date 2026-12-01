# === Stage 33: Импорт из JSON ===
# Project: RepairCafe
import json


def load_requests_from_json(json_string):
    """
    Parse a JSON string of repair requests.
    Returns a tuple (accepted, rejected) where accepted is a list of valid
    request dictionaries and rejected is a list of (index, error_message)
    tuples for records that failed validation.
    """
    accepted = []
    rejected = []
    try:
        raw_records = json.loads(json_string)
    except json.JSONDecodeError as err:
        return accepted, [(-1, f"Invalid JSON syntax: {err}")]

    if not isinstance(raw_records, list):
        return accepted, [("0", "Top-level value must be a list of records")]

    for index, record in enumerate(raw_records):
        try:
            record = _validate_record(record)
            if record is None:
                rejected.append((index, "Missing required fields"))
                continue
            if not isinstance(record, dict):
                rejected.append((index, "Record must be an object"))
                continue
            accepted.append(record)
        except (TypeError, ValueError) as err:
            rejected.append((index, f"{err}"))

    return accepted, rejected


def _validate_record(record):
    """
    Validate a single repair request record.
    Returns the cleaned record dict or None if invalid.
    """
    if not isinstance(record, dict):
        return None

    device = record.get("device")
    fault = record.get("fault")
    master = record.get("master")
    date = record.get("date")

    missing = [field for field in ("device", "fault", "master", "date")
               if record.get(field) in (None, "")]
    if missing:
        return None

    try:
        parsed_date = _parse_date(date)
    except (ValueError, TypeError):
        return None

    return {
        "device": str(device).strip(),
        "fault": str(fault).strip(),
        "master": str(master).strip(),
        "date": parsed_date,
    }


def _parse_date(value):
    """
    Normalize a date string into 'YYYY-MM-DD'.
    Raises ValueError if the value cannot be parsed.
    """
    if isinstance(value, (int, float)):
        timestamp = int(value)
        return _datetime.fromtimestamp(timestamp).strftime("%Y-%m-%d")
    if not isinstance(value, str):
        raise ValueError("Date must be a string or number")

    trimmed = value.strip()
    formats = ("%Y-%m-%d", "%d.%m.%Y", "%m/%d/%Y", "%d-%m-%Y")
    for fmt in formats:
        try:
            return _datetime.strptime(trimmed, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue

    raise ValueError(f"Unrecognized date format: {value!r}")


import datetime as _datetime
