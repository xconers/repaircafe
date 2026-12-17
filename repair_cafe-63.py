# === Stage 63: Обработка ошибок верхнего уровня ===
# Project: RepairCafe
import sys


def run_repair_cafe():
    exit_code = 0
    try:
        try:
            orders = load_orders()
            parts = load_parts()
            print("RepairCafe ready with", len(orders), "order(s) and", len(parts), "part(s)")
            process_orders(orders, parts)
        except FileNotFoundError as exc:
            print("ERROR: required file missing:", exc.filename)
            exit_code = 1
        except ValueError as exc:
            print("ERROR: invalid data:", exc)
            exit_code = 2
        except PermissionError as exc:
            print("ERROR: permission denied accessing file:", exc.filename)
            exit_code = 3
        except OSError as exc:
            print("ERROR: system error:", exc)
            exit_code = 4
    except KeyboardInterrupt:
        print("Interrupted by user")
        exit_code = 130
    except Exception as exc:
        print("UNEXPECTED ERROR:", type(exc).__name__, exc)
        exit_code = 99
    return exit_code


def load_orders(path="orders.txt"):
    orders = []
    try:
        with open(path, "r", encoding="utf-8") as handle:
            for line in handle:
                line = line.strip()
                if not line:
                    continue
                device, fault, master, date = line.split(",")
                orders.append(Order(device.strip(), fault.strip(), master.strip(), date.strip()))
    except FileNotFoundError as exc:
        raise
    except PermissionError as exc:
        raise
    except OSError as exc:
        raise
    return orders


def load_parts(path="parts.txt"):
    parts = []
    try:
        with open(path, "r", encoding="utf-8") as handle:
            for line in handle:
                line = line.strip()
                if not line:
                    continue
                name, count, price = line.split(",")
                parts.append(Part(name.strip(), int(count), float(price)))
    except FileNotFoundError as exc:
        raise
    except PermissionError as exc:
        raise
    except (ValueError, OSError) as exc:
        raise


def process_orders(orders, parts):
    for order in orders:
        try:
            available = find_part(parts, order.device)
            if available:
                order.result = "Fixed with " + available.name
            else:
                order.result = "Needs part: " + order.device
            print(order)
        except ValueError as exc:
            print("ERROR:", order.device, exc)


def find_part(parts, device):
    for part in parts:
        if device.lower() in part.name.lower():
            return part
    return None


class Order:
    def __init__(self, device, fault, master, date):
        self.device = device
        self.fault = fault
        self.master = master
        self.date = date
        self.result = None

    def __str__(self):
        return "Order: " + self.device + " | " + self.fault + " | " + self.master + " | " + self.date + " | " + self.result


class Part:
    def __init__(self, name, count, price):
        self.name = name
        self.count = count
        self.price = price


if __name__ == "__main__":
    sys.exit(run_repair_cafe())
