# === Stage 46: Буфер журнала ===
# Project: RepairCafe
from collections import deque


class LogBuffer:
    """In-memory circular buffer of the most recent journal messages."""

    def __init__(self, capacity):
        self.capacity = max(1, int(capacity))
        self._messages = deque(maxlen=self.capacity)

    def add(self, message):
        self._messages.append(message)

    def __len__(self):
        return len(self._messages)

    def __iter__(self):
        return iter(list(self._messages))

    def last(self, count=1):
        count = max(1, int(count))
        return list(self._messages)[-count:]

    def snapshot(self):
        return list(self._messages)


def format_journal_entry(entry):
    parts = []
    if "timestamp" in entry and entry["timestamp"] is not None:
        parts.append(entry["timestamp"])
    if "level" in entry and entry["level"] is not None:
        parts.append(f"[{entry['level']}]")
    parts.append(entry["message"])
    return " ".join(part for part in parts if part)


def build_journal_log(events, capacity=50):
    buffer = LogBuffer(capacity)
    for event in events:
        buffer.add(format_journal_entry(event))
    return buffer


if __name__ == "__main__":
    demo_events = [
        {"timestamp": "2024-01-01 09:00:00", "level": "INFO", "message": "Repair request #1001 received"},
        {"timestamp": "2024-01-01 09:05:00", "level": "DEBUG", "message": "Loading spare part catalog"},
        {"timestamp": "2024-01-01 09:10:00", "level": "WARN", "message": "Spare part P-42 out of stock"},
        {"timestamp": "2024-01-01 09:15:00", "level": "INFO", "message": "Technician assigned to request #1001"},
        {"timestamp": "2024-01-01 09:30:00", "level": "INFO", "message": "Repair completed for request #1001"},
    ]

    log = build_journal_log(demo_events, capacity=3)

    print(f"Buffer capacity: {log.capacity}")
    print(f"Number of stored messages: {len(log)}")
    print("Last message:", log.last(1)[0])
    print("Last three messages:")
    for message in log.last(3):
        print("  -", message)
    print("Full snapshot:")
    for message in log.snapshot():
        print("  -", message)
