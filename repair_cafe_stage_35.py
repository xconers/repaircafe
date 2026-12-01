# === Stage 35: Импорт из CSV ===
# Project: RepairCafe
"""RepairCafe CSV import module.

Implements parsing of CSV-formatted strings with header mapping and
skipping of blank lines. Standard library only.
"""

import csv
import io


def _normalize_header(value):
    """Return a normalized header key.

    Trims surrounding whitespace and lowercases the value so that
    header matching is case-insensitive and whitespace-insensitive.
    """
    return value.strip().lower()


def build_field_mapping(fieldnames):
    """Build a mapping from normalized header names to column indices.

    Args:
        fieldnames: An iterable of the CSV header names, in order.

    Returns:
        A dict mapping normalized header names to their original index
        in the header sequence. Raises ValueError if any header appears
        more than once.
    """
    mapping = {}
    for index, name in enumerate(fieldnames):
        normalized = _normalize_header(name)
        if normalized in mapping:
            raise ValueError(f"Duplicate column header: {name!r}")
        mapping[normalized] = index
    return mapping


def iter_csv_rows(csv_text, fieldnames):
    """Iterate over non-empty CSV rows as dicts.

    Args:
        csv_text: The raw CSV data as a string.
        fieldnames: The list of CSV header names.

    Yields:
        Dicts mapping each normalized header name to its string value.
        Blank lines are skipped.
    """
    reader = csv.DictReader(io.StringIO(csv_text), fieldnames=fieldnames)
    mapping = build_field_mapping(reader.fieldnames)
    for raw_row in reader:
        if raw_row is None:
            continue
        if all(value.strip() == "" for value in raw_row.values()):
            continue
        yield {key: raw_row[index] for key, index in mapping.items()}


def parse_csv_to_records(csv_text, fieldnames):
    """Parse a CSV string into a list of record dicts.

    Args:
        csv_text: The raw CSV data as a string.
        fieldnames: The list of CSV header names.

    Returns:
        A list of dicts mapping each normalized header name to its
        string value. Blank lines are skipped.
    """
    return list(iter_csv_rows(csv_text, fieldnames))


if __name__ == "__main__":
    sample = (
        "device,problem,technician,date\n"
        "washing machine,does not spin,ivan,2024-05-01\n\n"
        "blender,motor noise,anna,2024-05-02\n"
    )
    headers = ["device", "problem", "technician", "date"]
    for record in parse_csv_to_records(sample, headers):
        print(record)
