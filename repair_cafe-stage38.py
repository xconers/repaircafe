# === Stage 38: Отчёт в Markdown ===
# Project: RepairCafe
from datetime import datetime
from typing import List, Optional


def report_to_markdown(reports: List[dict]) -> str:
    """Render repair reports as a Markdown table.

    Each report is a dictionary with keys:
      device, fault, master, date, status, parts
    The output is a Markdown table with a header row and a separator row.
    """
    header = ["#", "Device", "Fault", "Master", "Date", "Status"]
    lines = ["#", "Device", "Fault", "Master", "Date", "Status", ""]
    lines.append("---".join(header))

    for index, report in enumerate(reports, start=1):
        device = report.get("device", "")
        fault = report.get("fault", "")
        master = report.get("master", "")
        date = report.get("date", "")
        status = report.get("status", "")

        parts = report.get("parts", [])
        parts_text = ", ".join(parts) if parts else "-"

        lines.append([index, device, fault, master, date, status, parts_text])

    return "\n".join(lines)


def format_report_markdown(reports: List[dict], title: str) -> str:
    """Compose a Markdown document with a title and report table."""
    document = [f"# {title}", ""]
    document.append(report_to_markdown(reports))
    return "\n".join(document)


def parse_markdown_table(markdown: str) -> List[dict]:
    """Parse a Markdown table produced by report_to_markdown.

    Returns a list of dictionaries with keys:
      index, device, fault, master, date, status, parts
    """
    table_lines = [line.strip() for line in markdown.splitlines() if line.strip()]

    if len(table_lines) < 2:
        return []

    header = table_lines[0].split("|")
    header = [cell.strip() for cell in header if cell.strip() != ""]

    rows = []
    for table_row in table_lines[2:]:
        cells = [cell.strip() for cell in table_row.split("|")]
        cells = [cell for cell in cells if cell != ""]

        if not cells:
            continue

        row = dict(zip(header, cells))
        rows.append(row)

    return rows


def main() -> None:
    sample_reports = [
        {
            "device": "Laptop",
            "fault": "No power",
            "master": "Alice",
            "date": "2024-01-15",
            "status": "Fixed",
            "parts": ["Battery", "Charger"],
        },
        {
            "device": "Phone",
            "fault": "Cracked screen",
            "master": "Bob",
            "date": "2024-01-16",
            "status": "Pending",
            "parts": [],
        },
    ]

    document = format_report_markdown(sample_reports, "RepairCafe Reports")
    print(document)

    parsed = parse_markdown_table(document)
    for record in parsed:
        print(record)


if __name__ == "__main__":
    main()
