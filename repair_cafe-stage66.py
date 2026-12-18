# === Stage 66: События приложения ===
# Project: RepairCafe
"""repair_events.py

Event system for RepairCafe. Subscribes listeners to repair changes and
invokes them when a repair request changes.
"""

from __future__ import annotations


class RepairEvent:
    """Represents a mutation of a repair request."""

    __slots__ = ("request_id", "field", "old_value", "new_value")

    def __init__(self, request_id: str, field: str, old_value, new_value):
        self.request_id = request_id
        self.field = field
        self.old_value = old_value
        self.new_value = new_value

    def __repr__(self) -> str:
        return (
            f"RepairEvent(request_id={self.request_id!r}, "
            f"field={self.field!r}, old={self.old_value!r}, "
            f"new={self.new_value!r})"
        )


class RepairEventBus:
    """Dispatches repair events to subscribed listeners."""

    def __init__(self) -> None:
        self._listeners = {}

    def subscribe(self, event_type: str, callback) -> None:
        """Register a callback for a given event type."""
        if event_type not in self._listeners:
            self._listeners[event_type] = []
        self._listeners[event_type].append(callback)

    def unsubscribe(self, event_type: str, callback) -> None:
        """Remove a previously registered callback."""
        handlers = self._listeners.get(event_type)
        if handlers and callback in handlers:
            handlers.remove(callback)

    def dispatch(self, event: RepairEvent) -> None:
        """Call every listener registered for the event type."""
        handlers = self._listeners.get(event.field)
        if handlers:
            for callback in list(handlers):
                callback(event)


def create_event_bus() -> RepairEventBus:
    """Factory returning a fresh event bus."""
    return RepairEventBus()
