# === Stage 40: Табличный вывод ===
# Project: RepairCafe
from textwrap import wrap


def truncate(value, width):
    """Return value sliced to at most `width` characters, keeping the whole string when possible."""
    text = "" if value is None else str(value)
    if len(text) <= width:
        return text
    if width <= 1:
        return "?"
    return text[: width - 1].rstrip() + "…"


def format_row(cells, widths):
    """Render a single record as a padded, truncated line using the given column widths."""
    parts = []
    for cell, width in zip(cells, widths):
        parts.append(truncate(cell, width))
    return "  ".join(parts).rstrip()


def print_table(headers, rows, widths):
    """Print a console table with aligned columns and a header separator line."""
    header_line = format_row(headers, widths)
    print(header_line)
    print("  ".join("-" * width for width in widths))
    for row in rows:
        print(format_row(row, widths))


def build_widths(headers, rows):
    """Compute per-column width as the maximum over the header and every row value."""
    widths = [len(header) for header in headers]
    for row in rows:
        for index, value in enumerate(row):
            widths[index] = max(widths[index], len(truncate(value, widths[index])))
    return widths


def render_reports(reports):
    """Build and print a table of repair results from a list of report records."""
    headers = ["Ticket", "Device", "Master", "Result"]
    rows = []
    for report in reports:
        rows.append(
            (
                report["ticket"],
                report["device"],
                report["master"],
                report["result"],
            )
        )
    widths = build_widths(headers, rows)
    print_table(headers, rows, widths)
