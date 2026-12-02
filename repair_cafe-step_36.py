# === Stage 36: Загрузка из файла ===
# Project: RepairCafe
import json
from datetime import datetime


def load_applications_from_file(path):
    """Load application records from a JSON file.

    Returns a list of application dicts. Handles a missing file
    by returning an empty list, and handles malformed content by
    raising a ValueError with a descriptive message.
    """
    try:
        with open(path, "r", encoding="utf-8") as file:
            raw = file.read()
    except FileNotFoundError:
        return []

    try:
        data = json.loads(raw)
    except json.JSONDecodeError as error:
        raise ValueError(f"Corrupted file '{path}': {error}")

    if isinstance(data, dict):
        data = [data]

    applications = []
    for index, record in enumerate(data):
        if not isinstance(record, dict):
            raise ValueError(f"Corrupted file '{path}': record {index} is not an object")

        applications.append({
            "id": record.get("id", f"APP-{index + 1:04d}"),
            "device": record.get("device"),
            "fault": record.get("fault"),
            "master": record.get("master"),
            "date": record.get("date", datetime.now().strftime("%Y-%m-%d")),
        })

    return applications


def save_applications_to_file(applications, path):
    """Save application records to a JSON file."""
    payload = {
        "applications": applications,
        "saved_at": datetime.now().isoformat(timespec="seconds"),
    }
    with open(path, "w", encoding="utf-8") as file:
        json.dump(payload, file, indent=2, ensure_ascii=False)
