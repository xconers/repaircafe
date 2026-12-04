# === Stage 41: Карточка записи ===
# Project: RepairCafe
from datetime import date


class RepairRequest:
    """A single repair request card."""

    def __init__(self, request_id, device, fault, master, request_date):
        self.request_id = request_id
        self.device = device
        self.fault = fault
        self.master = master
        self.request_date = request_date


class SparePart:
    """A spare part attached to a repair request."""

    def __init__(self, part_id, name, quantity, cost):
        self.part_id = part_id
        self.name = name
        self.quantity = quantity
        self.cost = cost


def build_request_card(request):
    """Render a compact card for one repair request with nested spare parts."""
    parts_lines = []
    for part in request.parts:
        total = part.quantity * part.cost
        parts_lines.append(f"    - {part.name} x{part.quantity} = {total}u")
    parts_block = "\n".join(parts_lines)
    card = (
        f"Request #{request.request_id}\n"
        f"Device: {request.device}\n"
        f"Fault: {request.fault}\n"
        f"Master: {request.master}\n"
        f"Date: {request.request_date}\n"
        f"Parts:\n{parts_block}"
    )
    return card


def sample_request_card():
    """Build a demo card to preview the layout."""
    request = RepairRequest(
        request_id=101,
        device="Laptop",
        fault="Won't power on",
        master="Alex",
        request_date=date(2024, 5, 1),
    )
    request.parts = [
        SparePart("P1", "Battery", 1, 2500),
        SparePart("P2", "Power cable", 1, 500),
    ]
    return build_request_card(request)


if __name__ == "__main__":
    print(sample_request_card())
