# === Stage 27: Ключевые метрики ===
# Project: RepairCafe
from collections import Counter


def compute_metrics(applications):
    """Return key project metrics from a list of repair applications.

    Each application is a dict with keys: device, fault, master, date.
    Returns a dict of computed metrics.
    """
    if not applications:
        return {
            "total_applications": 0,
            "total_devices": 0,
            "total_masters": 0,
            "most_requested_device": None,
            "most_common_fault": None,
            "most_active_master": None,
        }

    device_counter = Counter()
    fault_counter = Counter()
    master_counter = Counter()

    for app in applications:
        device_counter[app.get("device", "unknown")] += 1
        fault_counter[app.get("fault", "unknown")] += 1
        master_counter[app.get("master", "unknown")] += 1

    return {
        "total_applications": len(applications),
        "total_devices": len(device_counter),
        "total_masters": len(master_counter),
        "most_requested_device": device_counter.most_common(1)[0][0],
        "most_common_fault": fault_counter.most_common(1)[0][0],
        "most_active_master": master_counter.most_common(1)[0][0],
    }


def format_metrics_report(metrics):
    """Format metrics into a clean, readable text report."""
    width = 50
    lines = []

    lines.append("=" * width)
    lines.append("REPAIR CAFE - KEY METRICS REPORT".center(width))
    lines.append("=" * width)
    lines.append("")
    lines.append(f"Total applications    : {metrics['total_applications']}")
    lines.append(f"Distinct devices      : {metrics['total_devices']}")
    lines.append(f"Distinct masters      : {metrics['total_masters']}")
    lines.append("")
    lines.append(f"Most requested device : {metrics['most_requested_device']}")
    lines.append(f"Most common fault     : {metrics['most_common_fault']}")
    lines.append(f"Most active master    : {metrics['most_active_master']}")
    lines.append("")
    lines.append("=" * width)
    lines.append("")

    return "\n".join(lines)


def print_metrics(applications):
    """Compute and print the metrics report."""
    metrics = compute_metrics(applications)
    print(format_metrics_report(metrics))
