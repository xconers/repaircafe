# === Stage 32: Экспорт в JSON ===
# Project: RepairCafe
import json


def to_json_string(data, indent=2, sort_keys=True):
    """Serialize data into a JSON string with indentation and sorted keys."""
    return json.dumps(data, indent=indent, sort_keys=sort_keys, ensure_ascii=False)


def load_json_string(text):
    """Parse a JSON string back into Python data structures."""
    return json.loads(text)


def dumps_ticket(ticket):
    """Serialize a single ticket record into a JSON string."""
    return to_json_string(ticket)


def dumps_parts(parts):
    """Serialize a list of spare part records into a JSON string."""
    return to_json_string(parts)


if __name__ == "__main__":
    sample_ticket = {
        "device": "Laptop",
        "fault": "Won't power on",
        "master": "Alice",
        "date": "2024-05-17",
    }
    sample_parts = [
        {"id": "P001", "name": "Battery", "price": 19.99},
        {"id": "P002", "name": "Power cable", "price": 5.5},
    ]
    print(dumps_ticket(sample_ticket))
    print(dumps_parts(sample_parts))
