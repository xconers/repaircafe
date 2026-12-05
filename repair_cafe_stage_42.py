# === Stage 42: Цветной вывод ===
# Project: RepairCafe
import os


def color_enabled():
    return os.environ.get("NO_COLOR") is None


_ANSI = {
    "reset": "\033[0m",
    "bold": "\033[1m",
    "dim": "\033[2m",
    "red": "\033[31m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "blue": "\033[34m",
    "magenta": "\033[35m",
    "cyan": "\033[36m",
    "white": "\033[37m",
    "bright_red": "\033[91m",
    "bright_green": "\033[92m",
    "bright_yellow": "\033[93m",
    "bright_blue": "\033[94m",
}


def colorize(text, color):
    if not color_enabled() or color not in _ANSI:
        return text
    return f"{_ANSI[color]}{text}{_ANSI['reset']}"


def header(title):
    return colorize(title, "bright_blue")


def section(title):
    return f"{colorize(title, 'bold')}:{colorize('─' * (len(title) + 1), 'dim')}"


def success(message):
    return colorize(message, "green")


def warning(message):
    return colorize(message, "yellow")


def error(message):
    return colorize(message, "bright_red")


def info(message):
    return colorize(message, "cyan")


def dim(message):
    return colorize(message, "dim")


def paint_request(request, color="white"):
    lines = []
    lines.append(header(f"Request #{request['id']}"))
    lines.append(section("Device"))
    lines.append(f"  {colorize(str(request['device']), color)}")
    lines.append(section("Problem"))
    lines.append(f"  {colorize(str(request['fault']), color)}")
    if "master" in request:
        lines.append(section("Master"))
        lines.append(f"  {colorize(str(request['master']), 'cyan')}")
    if "date" in request:
        lines.append(section("Date"))
        lines.append(f"  {colorize(str(request['date']), 'dim')}")
    return "\n".join(lines)


def paint_part(part, color="white"):
    lines = []
    lines.append(header(f"Part #{part['id']}"))
    lines.append(section("Name"))
    lines.append(f"  {colorize(str(part['name']), color)}")
    if "sku" in part:
        lines.append(section("SKU"))
        lines.append(f"  {colorize(str(part['sku']), 'dim')}")
    if "price" in part:
        lines.append(section("Price"))
        lines.append(f"  {colorize(f'{part['price']} RUB', 'bright_green')}")
    return "\n".join(lines)
