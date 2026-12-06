# === Stage 44: Закупка запчастей ===
# Project: RepairCafe
from datetime import date


def find_open_requests(orders):
    """Return the subset of orders that are still open."""
    return [order for order in orders if order["status"] == "open"]


def requests_parts_map(orders):
    """Build a map from request id to the list of missing part names.

    Each open order is assumed to need a spare part named after its
    broken device. The map is keyed by the request id so that the same
    report can be generated for several requests sharing a part.
    """
    parts_by_request = {}
    for order in find_open_requests(orders):
        parts_by_request[order["id"]] = [order["device"]]
    return parts_by_request


def parts_for_purchase(orders):
    """Return the list of parts to buy for all open orders.

    The result contains one entry per open request. Every entry is a
    single-part list so callers can iterate over requests and, for each
    of them, look up the part by name in their inventory.
    """
    return [
        {"request_id": request_id, "parts": parts}
        for request_id, parts in requests_parts_map(orders).items()
    ]


def build_purchase_list(orders):
    """Build a purchase list from orders using date-based filtering.

    Only orders dated on or before today are considered, which lets the
    module skip future or already-processed requests without touching
    the rest of the code base.
    """
    today = date.today()
    open_orders = [
        order
        for order in orders
        if order["status"] == "open" and order["date"] <= today
    ]
    return [
        {"request_id": order["id"], "device": order["device"]}
        for order in open_orders
    ]


if __name__ == "__main__":
    sample_orders = [
        {
            "id": 1,
            "device": "phone",
            "defect": "screen broken",
            "master": "ivan",
            "date": date(2024, 1, 1),
            "status": "open",
        },
        {
            "id": 2,
            "device": "laptop",
            "defect": "battery dead",
            "master": "petr",
            "date": date(2024, 2, 1),
            "status": "open",
        },
        {
            "id": 3,
            "device": "tablet",
            "defect": "charging port",
            "master": "ivan",
            "date": date(2024, 3, 1),
            "status": "done",
        },
    ]

    print(parts_for_purchase(sample_orders))
    print(build_purchase_list(sample_orders))
