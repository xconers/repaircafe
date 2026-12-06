# === Stage 45: Настройки из окружения ===
# Project: RepairCafe
import os
from typing import Any


PROJECT_PREFIX = "REPAIR_CAFE"


def _prefix(name: str) -> str:
    return f"{PROJECT_PREFIX}_{name.upper()}"


def load_settings() -> dict[str, Any]:
    settings: dict[str, Any] = {}
    for key, value in os.environ.items():
        if not key.startswith(_prefix("prefix")):
            continue
        setting_name = key[len(_prefix("prefix")):]
        settings[setting_name.lower()] = _coerce(value)
    return settings


def _coerce(value: str) -> Any:
    if value.strip().lower() in ("true", "false"):
        return value.strip().lower() == "true"
    try:
        return int(value)
    except ValueError:
        try:
            return float(value)
        except ValueError:
            return value
