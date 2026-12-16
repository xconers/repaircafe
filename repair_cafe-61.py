# === Stage 61: Индексы по полям ===
# Project: RepairCafe
def build_device_index(requests):
    index = {}
    for req in requests:
        device = req.get("device")
        index.setdefault(device, []).append(req)
    return index


def build_fault_index(requests):
    index = {}
    for req in requests:
        fault = req.get("fault")
        index.setdefault(fault, []).append(req)
    return index


def lookup_by_device(device_index, device):
    return list(device_index.get(device, []))


def lookup_by_fault(fault_index, fault):
    return list(fault_index.get(fault, []))


def rebuild_indices(requests):
    return build_device_index(requests), build_fault_index(requests)


if __name__ == "__main__":
    sample = [
        {"device": "Laptop", "fault": "Battery", "master": "Alice", "date": "2024-01-01"},
        {"device": "Phone", "fault": "Screen", "master": "Bob", "date": "2024-01-02"},
        {"device": "Laptop", "fault": "Screen", "master": "Carol", "date": "2024-01-03"},
    ]
    device_index, fault_index = rebuild_indices(sample)
    print("Laptop:", lookup_by_device(device_index, "Laptop"))
    print("Battery:", lookup_by_fault(fault_index, "Battery"))
