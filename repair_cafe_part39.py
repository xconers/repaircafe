# === Stage 39: HTML-отчёт ===
# Project: RepairCafe
import html
from datetime import date


def render_report(applications, spares):
    """Render a simple HTML repair report as a string.

    applications: list of dicts with keys
        'device', 'fault', 'master', 'date'.
    spares: list of dicts with keys 'name', 'count'.
    All values are HTML-escaped to prevent breaking the markup.
    """
    def esc(value):
        return html.escape(str(value))

    lines = []
    lines.append("<!DOCTYPE html>")
    lines.append("<html lang='en'><head><meta charset='utf-8'>")
    lines.append("<title>RepairCafe Report</title></head><body>")
    lines.append("<h1>RepairCafe Report</h1>")
    lines.append("<h2>Applications</h2>")

    if not applications:
        lines.append("<p>No applications yet.</p>")
    else:
        lines.append("<table border='1' cellpadding='5'>")
        lines.append("<tr><th>Device</th><th>Fault</th>"
                     "<th>Master</th><th>Date</th></tr>")
        for app in applications:
            lines.append("<tr>")
            lines.append(f"<td>{esc(app['device'])}</td>")
            lines.append(f"<td>{esc(app['fault'])}</td>")
            lines.append(f"<td>{esc(app['master'])}</td>")
            lines.append(f"<td>{esc(app['date'])}</td>")
            lines.append("</tr>")
        lines.append("</table>")

    lines.append("<h2>Spares</h2>")
    if not spares:
        lines.append("<p>No spares available.</p>")
    else:
        lines.append("<ul>")
        for spare in spares:
            lines.append(f"<li>{esc(spare['name'])} - "
                         f"{esc(spare['count'])}</li>")
        lines.append("</ul>")

    lines.append(f"<p>Generated on {date.today()}</p>")
    lines.append("</body></html>")
    return "\n".join(lines)


if __name__ == "__main__":
    demo = render_report(
        [
            {
                "device": 'Laptop "X1" (with <script> and & ampersand)',
                "fault": "Won't power on",
                "master": "Alice & Bob",
                "date": "2025-01-31",
            },
        ],
        [{"name": "Battery", "count": 3}, {"name": "Hinge", "count": 1}],
    )
    print(demo)
