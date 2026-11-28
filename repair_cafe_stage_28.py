# === Stage 28: Активность по дням недели ===
# Project: RepairCafe
"""RepairCafe text activity map.

This module renders a text activity map by days of the week,
showing which repair requests were handled on each weekday.
"""

from collections import defaultdict
from datetime import date

WEEKDAYS = [
    "Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun",
]


class ActivityMap:
    """Build a text activity map from repair requests."""

    def __init__(self, requests):
        self.requests = requests
        self.by_day = defaultdict(list)

    def build(self):
        for request in self.requests:
            day = request.date.weekday()
            self.by_day[day].append(request)
        return self

    def render(self):
        lines = []
        lines.append("Activity map by day of week")
        lines.append("=" * 30)
        for index, name in enumerate(WEEKDAYS):
            items = self.by_day.get(index, [])
            count = len(items)
            devices = ", ".join(sorted({item.device for item in items}))
            lines.append(f"{name} ({count}): {devices}")
        return "\n".join(lines)


def activity_map_text(requests):
    return ActivityMap(requests).build().render()
