# === Stage 34: Экспорт в CSV ===
# Project: RepairCafe
import csv
import io


def _escape_field(value):
    if value is None:
        return ""
    text = str(value)
    if any(ch in text for ch in (",", '"', "\n", "\r")):
        return '"' + text.replace('"', '""') + '"'
    return text


def _row_to_csv_string(fields):
    buffer = io.StringIO()
    writer = csv.writer(buffer, quoting=csv.QUOTE_MINIMAL, escapechar="\\")
    writer.writerow(fields)
    return buffer.getvalue()


def export_request_to_csv(request):
    fields = [
        _escape_field(request.get("device")),
        _escape_field(request.get("fault")),
        _escape_field(request.get("master")),
        _escape_field(request.get("date")),
    ]
    return _row_to_csv_string(fields)


def export_parts_to_csv(parts):
    buffer = io.StringIO()
    writer = csv.writer(buffer, quoting=csv.QUOTE_MINIMAL, escapechar="\\")
    writer.writerow(["id", "name", "quantity", "price"])
    for part in parts:
        writer.writerow([
            part.get("id"),
            part.get("name"),
            part.get("quantity"),
            part.get("price"),
        ])
    return buffer.getvalue()


if __name__ == "__main__":
    sample_request = {
        "device": 'Laptop, screen cracked',
        "fault": 'Battery does not hold charge',
        "master": 'Alice "The Fixer" Johnson',
        "date": "2024-05-17",
    }
    print(export_request_to_csv(sample_request))

    sample_parts = [
        {"id": 1, "name": "Screen", "quantity": 3, "price": 19.99},
        {"id": 2, "name": 'Battery, lithium', "quantity": 1, "price": 29.5},
    ]
    print(export_parts_to_csv(sample_parts))
