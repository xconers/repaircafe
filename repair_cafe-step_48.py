# === Stage 48: Интерактивное меню ===
# Project: RepairCafe
from repair_cafe import create_order


def show_create_order_menu():
    """Interactive menu for creating a new repair order."""
    while True:
        print("\n--- Create Order ---")
        print("1. Create a new order")
        print("2. Back")
        choice = input("Choose an option (1 or 2): ").strip()
        if choice == "1":
            create_order()
        elif choice == "2":
            print("Returning to main menu.")
            break
        else:
            print("Invalid option. Please enter 1 or 2.")


def create_order():
    """Prompt the user to enter a new repair order."""
    device = input("Device: ").strip()
    while not device:
        print("Device cannot be empty.")
        device = input("Device: ").strip()

    fault = input("Fault: ").strip()
    while not fault:
        print("Fault cannot be empty.")
        fault = input("Fault: ").strip()

    print("\nAvailable masters:")
    masters = create_order.masters()
    for index, master in enumerate(masters, start=1):
        print(f"  {index}. {master}")

    print("0. No master")
    master_choice = input("Select a master (0 or 1-{}): ".format(len(masters))).strip()
    while not master_choice.isdigit():
        print("Please enter a number.")
        master_choice = input("Select a master (0 or 1-{}): ".format(len(masters))).strip()

    master = masters[int(master_choice) - 1] if master_choice.isdigit() and 0 < int(master_choice) <= len(masters) else None

    while True:
        print("\nAvailable parts:")
        parts = create_order.parts()
        for index, part in enumerate(parts, start=1):
            print(f"  {index}. {part}")
        print("0. No part")
        part_choice = input("Select a part (0 or 1-{}) or press Enter: ".format(len(parts))).strip()
        if not part_choice:
            break
        if not part_choice.isdigit():
            print("Please enter a number.")
            continue
        if 0 < int(part_choice) <= len(parts):
            break
        print("Please enter a valid part number.")

    order = create_order.create(device, fault, master, part)
    print("\nOrder created with id:", order.id)
