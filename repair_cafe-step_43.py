# === Stage 43: Настройки приложения ===
# Project: RepairCafe
APP_DEFAULTS = {
    "app_name": "RepairCafe",
    "language": "en",
    "timezone": "UTC",
    "currency": "RUB",
    "status_options": ["open", "in_progress", "done", "cancelled"],
    "device_options": ["laptop", "phone", "tablet", "watch", "other"],
    "max_upload_size": 10485760,
    "notification_email": "admin@repaircafe.local",
    "working_hours": {"start": "10:00", "end": "20:00"},
    "default_warranty_days": 30,
}


def validate_setting(key, value, options=None):
    if key not in APP_DEFAULTS:
        raise KeyError(f"Unknown setting: {key}")
    if value is None:
        return APP_DEFAULTS[key]
    if options and value not in options:
        raise ValueError(f"Invalid value for {key}: {value}")
    return value


def get_setting(key, fallback=None):
    return APP_DEFAULTS.get(key, fallback)


def apply_overrides(overrides):
    changed = {}
    for key, value in overrides.items():
        if key not in APP_DEFAULTS:
            raise KeyError(f"Unknown setting: {key}")
        APP_DEFAULTS[key] = value
        changed[key] = value
    return changed


def reset_settings():
    for key, value in APP_DEFAULTS.items():
        if not isinstance(value, (list, dict)):
            APP_DEFAULTS[key] = value
    return APP_DEFAULTS


def build_config():
    return dict(APP_DEFAULTS)
