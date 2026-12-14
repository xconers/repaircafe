# === Stage 58: Проверки на случайных данных ===
# Project: RepairCafe
import random

def generate_device(seed):
    devices = ["Laptop", "Phone", "Tablet", "Monitor", "Headphones", "Keyboard", "Mouse", "Camera"]
    return random.Random(seed).choice(devices)

def generate_fault(seed):
    faults = ["Won't power on", "Screen cracked", "Overheating", "Battery dead",
              "Charging issue", "Water damage", "Software glitch", "Broken button"]
    return random.Random(seed).choice(faults)

def generate_master(seed):
    masters = ["Alice", "Bob", "Charlie", "Diana", "Evan", "Fiona"]
    return random.Random(seed).choice(masters)

def generate_part(seed):
    parts = [
        {"name": "Battery", "price": 25.0},
        {"name": "Screen", "price": 80.0},
        {"name": "Charger", "price": 15.0},
        {"name": "Power Button", "price": 8.0},
        {"name": "Cable", "price": 10.0},
        {"name": "Glue", "price": 5.0},
    ]
    return random.Random(seed).choice(parts)

def generate_date(seed):
    year = 2024
    month = random.Random(seed).randint(1, 12)
    day = random.Random(seed + 1).randint(1, 28)
    return f"{year}-{month:02d}-{day:02d}"

def build_claim(seed):
    return {
        "id": seed,
        "device": generate_device(seed),
        "fault": generate_fault(seed),
        "master": generate_master(seed),
        "date": generate_date(seed),
    }

def build_part(seed):
    return generate_part(seed)

def create_random_batch(count, seed):
    claims = [build_claim(seed + i) for i in range(count)]
    parts = [build_part(seed + i) for i in range(count)]
    return claims, parts

if __name__ == "__main__":
    claims, parts = create_random_batch(20, 42)
    for claim in claims:
        print(claim)
    for part in parts:
        print(part)
