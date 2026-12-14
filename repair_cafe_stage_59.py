# === Stage 59: Замеры производительности ===
# Project: RepairCafe
import time
import random
from datetime import date


def build_demo_records(count=1000):
    devices = ["laptop", "phone", "tablet", "tv", "microwave", "washing machine", "refrigerator", "blender"]
    faults = ["broken screen", "no power", "overheating", "leak", "dead battery", "flickering", "noise", "not heating"]
    masters = ["Anna", "Ivan", "Maria", "Dmitry", "Elena"]
    records = []
    d = date(2024, 1, 1)
    for i in range(count):
        records.append({
            "id": i,
            "device": random.choice(devices),
            "fault": random.choice(faults),
            "master": random.choice(masters),
            "service_date": d.toordinal(),
        })
    return records


def build_demo_parts(count=1000):
    part_names = ["screen", "battery", "cable", "bolt", "filter", "heating element", "motor", "panel"]
    parts = []
    for i in range(count):
        parts.append({
            "id": i,
            "name": random.choice(part_names),
            "price": random.randint(100, 5000),
            "in_stock": random.choice([True, False]),
        })
    return parts


def time_operation(operation, label):
    start = time.perf_counter()
    result = operation()
    elapsed = time.perf_counter() - start
    print(f"[{label}] {elapsed * 1000:.3f} ms")
    return result


if __name__ == "__main__":
    records = build_demo_records(1000)
    parts = build_demo_parts(1000)

    time_operation(lambda: len(records), "build_records")
    time_operation(lambda: sum(1 for r in records if r["in_stock"] if False), "dummy_loop")
    time_operation(lambda: sorted(records, key=lambda r: r["service_date"]), "sort_records")
    time_operation(lambda: [r for r in records if r["device"] == "laptop"], "filter_records")
    time_operation(lambda: {r["master"]: sum(1 for r in records if r["master"] == r["master"]) for r in records}, "group_records")
    time_operation(lambda: sorted(parts, key=lambda p: p["price"]), "sort_parts")
    time_operation(lambda: [p for p in parts if p["in_stock"]], "filter_parts")
    time_operation(lambda: max(parts, key=lambda p: p["price"]), "max_price_part")
