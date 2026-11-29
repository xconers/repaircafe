# === Stage 31: Сериализация ===
# Project: RepairCafe
from typing import Any, Dict, List, Optional


def serialize_request(request: Dict[str, Any], version: int = 1) -> Dict[str, Any]:
    """Serialize a repair request into a versioned dictionary."""
    payload: Dict[str, Any] = {
        "format_version": version,
        "device": request.get("device", ""),
        "fault": request.get("fault", ""),
        "master_id": request.get("master_id"),
        "date": request.get("date"),
    }
    return payload


def deserialize_request(data: Dict[str, Any]) -> Dict[str, Any]:
    """Deserialize a repair request and validate the format version."""
    supported_version = 1
    version = data.get("format_version", supported_version)
    if version != supported_version:
        raise ValueError(f"Unsupported request format version: {version}")
    return {
        "device": data.get("device", ""),
        "fault": data.get("fault", ""),
        "master_id": data.get("master_id"),
        "date": data.get("date"),
    }


def serialize_part(part: Dict[str, Any], version: int = 1) -> Dict[str, Any]:
    """Serialize a spare part into a versioned dictionary."""
    payload: Dict[str, Any] = {
        "format_version": version,
        "name": part.get("name", ""),
        "sku": part.get("sku", ""),
        "price": part.get("price", 0.0),
        "stock": part.get("stock", 0),
    }
    return payload


def deserialize_part(data: Dict[str, Any]) -> Dict[str, Any]:
    """Deserialize a spare part and validate the format version."""
    supported_version = 1
    version = data.get("format_version", supported_version)
    if version != supported_version:
        raise ValueError(f"Unsupported part format version: {version}")
    return {
        "name": data.get("name", ""),
        "sku": data.get("sku", ""),
        "price": float(data.get("price", 0.0)),
        "stock": int(data.get("stock", 0)),
    }


def serialize_collection(items: List[Dict[str, Any]], version: int = 1) -> Dict[str, Any]:
    """Serialize a list of items into a versioned collection dictionary."""
    return {
        "format_version": version,
        "items": [serialize_request(item, version) for item in items],
    }


def deserialize_collection(data: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Deserialize a versioned collection back into a list of items."""
    supported_version = 1
    version = data.get("format_version", supported_version)
    if version != supported_version:
        raise ValueError(f"Unsupported collection format version: {version}")
    return [deserialize_request(item) for item in data.get("items", [])]
