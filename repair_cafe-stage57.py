# === Stage 57: Тесты граничных случаев ===
# Project: RepairCafe
import datetime


class InvalidDateError(ValueError):
    pass


class InvalidStringError(ValueError):
    pass


def normalize_date(value):
    """Return a valid datetime.date or raise InvalidDateError."""
    if isinstance(value, datetime.datetime):
        return value.date()
    if isinstance(value, datetime.date):
        return value
    if isinstance(value, str):
        cleaned = value.strip()
        if not cleaned:
            raise InvalidDateError("empty date string")
        for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%m/%d/%Y", "%d-%m-%Y"):
            try:
                return datetime.datetime.strptime(cleaned, fmt).date()
            except ValueError:
                continue
        raise InvalidDateError(f"unrecognized date format: {value!r}")
    raise InvalidDateError(f"unsupported date type: {type(value).__name__}")


def validate_device(value, max_length=255):
    """Validate a device name, allowing empty and very long strings."""
    if value is None:
        return ""
    if isinstance(value, str):
        cleaned = value.strip()
        if not cleaned:
            return ""
        if len(cleaned) > max_length:
            raise InvalidStringError(
                f"device name too long: {len(cleaned)} > {max_length}"
            )
        return cleaned
    raise InvalidStringError(f"unsupported device type: {type(value).__name__}")


def validate_symptom(value, max_length=1000):
    """Validate a symptom description, allowing empty and very long strings."""
    if value is None:
        return ""
    if isinstance(value, str):
        cleaned = value.strip()
        if not cleaned:
            return ""
        if len(cleaned) > max_length:
            raise InvalidStringError(
                f"symptom too long: {len(cleaned)} > {max_length}"
            )
        return cleaned
    raise InvalidStringError(f"unsupported symptom type: {type(value).__name__}")


def validate_part_number(value, max_length=64):
    """Validate a spare part identifier, allowing empty and very long strings."""
    if value is None:
        return ""
    if isinstance(value, str):
        cleaned = value.strip()
        if not cleaned:
            return ""
        if len(cleaned) > max_length:
            raise InvalidStringError(
                f"part number too long: {len(cleaned)} > {max_length}"
            )
        return cleaned
    raise InvalidStringError(f"unsupported part number type: {type(value).__name__}")


def validate_result(value, max_length=2000):
    """Validate a repair result description, allowing empty and very long strings."""
    if value is None:
        return ""
    if isinstance(value, str):
        cleaned = value.strip()
        if not cleaned:
            return ""
        if len(cleaned) > max_length:
            raise InvalidStringError(
                f"result too long: {len(cleaned)} > {max_length}"
            )
        return cleaned
    raise InvalidStringError(f"unsupported result type: {type(value).__name__}")


def build_request(device, symptom, master, request_date):
    """Create a validated repair request from raw inputs."""
    device_name = validate_device(device)
    symptom_text = validate_symptom(symptom)
    if not master:
        raise InvalidStringError("master must not be empty")
    normalized_date = normalize_date(request_date)
    return {
        "device": device_name,
        "symptom": symptom_text,
        "master": master.strip(),
        "date": normalized_date,
    }


def build_part(part_number, description):
    """Create a validated spare part record."""
    number = validate_part_number(part_number)
    text = validate_result(description)
    return {"number": number, "description": text}


if __name__ == "__main__":
    sample = build_request(
        device="Laptop",
        symptom="Does not turn on",
        master="Alice",
        request_date="2024-01-15",
    )
    print(sample)
