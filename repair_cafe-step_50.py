# === Stage 50: Пошаговый ввод ===
# Project: RepairCafe
def create_order():
    print("Create a new order")
    device = input("Device: ")
    if not device.strip():
        print("Device is required")
        return None
    fault = input("Fault: ")
    if not fault.strip():
        print("Fault is required")
        return None
    master = input("Master: ")
    if not master.strip():
        print("Master is required")
        return None
    order = {
        "device": device.strip(),
        "fault": fault.strip(),
        "master": master.strip(),
        "date": None,
    }
    return order
