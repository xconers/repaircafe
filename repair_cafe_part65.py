# === Stage 65: Система плагинов ===
# Project: RepairCafe
"""Plugin registry: registration and invocation of repair-extension functions."""


class PluginRegistry:
    """Simple registry that stores named plugin functions and dispatches calls."""

    def __init__(self):
        self._plugins = {}

    def register(self, name, func):
        """Register a plugin function under a string name.

        Later registrations with the same name replace the previous one.
        """
        self._plugins[name] = func
        return func

    def has(self, name):
        """Return True if a plugin with the given name is registered."""
        return name in self._plugins

    def invoke(self, name, *args, **kwargs):
        """Call the plugin identified by name and return its result.

        Raises KeyError if no plugin with that name is registered.
        """
        func = self._plugins[name]
        return func(*args, **kwargs)

    def names(self):
        """Return a list of all registered plugin names."""
        return sorted(self._plugins.keys())


def make_result_plugin(registry):
    """Create a plugin that builds a human-readable repair result string.

    The plugin accepts a repair record (dict) and returns a formatted summary.
    """
    def build_result(record):
        device = record.get("device", "unknown device")
        fault = record.get("fault", "no fault specified")
        master = record.get("master", "unassigned")
        date = record.get("date", "undated")
        status = record.get("status", "open")
        summary = (
            f"Device: {device}\n"
            f"Fault: {fault}\n"
            f"Master: {master}\n"
            f"Date: {date}\n"
            f"Status: {status}"
        )
        return summary

    return registry.register("build_result", build_result)


def make_greeting_plugin(registry):
    """Create a plugin that returns a greeting for the repair cafe."""
    def greet(name="RepairCafe"):
        return f"Welcome to {name}!"

    return registry.register("greet", greet)


def demo():
    registry = PluginRegistry()
    make_result_plugin(registry)
    make_greeting_plugin(registry)

    print(registry.names())
    print(registry.invoke("greet", "RepairCafe"))

    record = {
        "device": "Laptop",
        "fault": "Battery not charging",
        "master": "Alice",
        "date": "2024-06-01",
        "status": "completed",
    }
    print(registry.invoke("build_result", record))


if __name__ == "__main__":
    demo()
