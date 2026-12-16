# === Stage 62: Генератор демо-данных ===
# Project: RepairCafe
import random
import string
from datetime import date, timedelta

DEVICES = [
    "Laptop", "Smartphone", "Tablet", "Bluetooth Headphones", "Wireless Mouse",
    "Mechanical Keyboard", "Gaming Monitor", "Power Bank", "Smart Watch",
    "USB-C Hub", "Webcam", "External SSD", "Laptop Stand", "E-Reader",
]

SYMPTOMS = [
    "Battery does not hold charge", "Screen flickers and turns off",
    "Charging port is loose", "Overheats during use", "Won't power on",
    "Bluetooth not connecting", "Speaker produces crackling sound",
    "Touchscreen unresponsive", "Camera not working", "Keyboard keys stuck",
    "Software freezes randomly", "Loud fan noise", "Water damage",
    "Cracked display glass",
]

MASTERS = [
    "Alex Petrov", "Maria Ivanova", "Dmitry Kozlov", "Elena Sidorova",
    "Igor Novikov", "Anna Volkova", "Sergei Mikhailov", "Olga Fedorova",
]

PART_NAMES = [
    "Lithium Battery", "Display Panel", "Charging Port", "Speaker Driver",
    "USB-C Cable", "Screen Digitizer", "Microphone Module", "Touch Screen",
    "Mainboard", "Processor", "RAM Module", "Power Adapter",
]


def _random_word(rng):
    return "".join(rng.choice(string.ascii_lowercase) for _ in range(6))


def _random_name(rng):
    first = rng.choice(string.ascii_uppercase) + "".join(
        rng.choice(string.ascii_lowercase) for _ in range(4)
    )
    last = "".join(rng.choice(string.ascii_uppercase) for _ in range(2)) + "".join(
        rng.choice(string.ascii_lowercase) for _ in range(5)
    )
    return first + " " + last


def generate_requests(count, start_year=2023, seed=42):
    rng = random.Random(seed)
    requests = []
    current = date(start_year, 1, 1)
    for _ in range(count):
        day_offset = rng.randint(0, 364)
        current = date(start_year, 1, 1) + timedelta(days=day_offset)
        requests.append({
            "id": rng.randint(100000, 999999),
            "device": rng.choice(DEVICES),
            "symptom": rng.choice(SYMPTOMS),
            "master": rng.choice(MASTERS),
            "date": current.isoformat(),
        })
    return requests


def generate_parts(count, seed=100):
    rng = random.Random(seed)
    parts = []
    for _ in range(count):
        parts.append({
            "id": rng.randint(100000, 999999),
            "name": rng.choice(PART_NAMES),
            "price": round(rng.uniform(300, 8000), 2),
            "stock": rng.randint(0, 50),
            "supplier": _random_name(rng),
        })
    return parts


def generate_repair_results(count, seed=2024):
    rng = random.Random(seed)
    results = []
    for _ in range(count):
        results.append({
            "id": rng.randint(100000, 999999),
            "request_id": rng.randint(100000, 999999),
            "part_used": rng.choice(PART_NAMES),
            "cost": round(rng.uniform(200, 5000), 2),
            "status": rng.choice(["success", "success", "success", "failed"]),
            "notes": "Replaced faulty component and tested functionality.",
        })
    return results
