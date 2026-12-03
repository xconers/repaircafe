# === Stage 37: Ротация резервных копий ===
# Project: RepairCafe
"""RepairCafe backup module with rotation: keep only the last N backups."""

import json
import os
import shutil
import time
from datetime import datetime

BACKUP_DIR = "backups"
DEFAULT_KEEP = 5


def _backup_path(filename):
    return os.path.join(BACKUP_DIR, filename)


def _list_backups(filename):
    backups = []
    if not os.path.isdir(BACKUP_DIR):
        return backups
    for name in os.listdir(BACKUP_DIR):
        if not name.startswith(filename):
            continue
        full = _backup_path(name)
        if os.path.isfile(full):
            backups.append((full, os.path.getmtime(full), name))
    backups.sort(key=lambda item: item[1])
    return backups


def create_backup(filename, data, keep=DEFAULT_KEEP):
    os.makedirs(BACKUP_DIR, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = _backup_path(f"{timestamp}-{filename}.json")
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2)
    _rotate(keep)
    return path


def _rotate(keep):
    backups = _list_backups(".json")
    if len(backups) <= keep:
        return
    for stale in backups[keep:]:
        try:
            os.remove(stale[0])
        except OSError:
            continue


def list_backups(filename):
    backups = _list_backups(filename)
    result = []
    for full, mtime, name in backups:
        result.append({
            "name": name,
            "created": datetime.fromtimestamp(mtime).isoformat(timespec="seconds"),
            "age_seconds": int(time.time() - mtime),
        })
    return result


def load_latest(filename):
    backups = _list_backups(filename)
    if not backups:
        return None
    full = backups[0][0]
    with open(full, "r", encoding="utf-8") as handle:
        return json.load(handle)


def restore(filename, data):
    os.makedirs(BACKUP_DIR, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = _backup_path(f"{timestamp}-restore-{filename}.json")
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2)
    return path


def cleanup_old(keep=DEFAULT_KEEP):
    _rotate(keep)
    return len(_list_backups(".json"))
