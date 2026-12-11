# === Stage 51: Постраничная навигация ===
# Project: RepairCafe
"""Pagination helper for RepairCafe: page navigation independent of the terminal."""

from __future__ import annotations

from typing import List, Sequence, Tuple


def clamp(value: int, lowest: int, highest: int) -> int:
    """Constrain value to the inclusive range [lowest, highest]."""
    return max(lowest, min(highest, value))


def build_pages(total: int, page_size: int) -> List[Tuple[int, int]]:
    """Return a list of (start, stop) index tuples for the given total and page size."""
    if page_size <= 0:
        raise ValueError("page_size must be a positive integer")
    pages: List[Tuple[int, int]] = []
    start = 0
    while start < total:
        stop = min(start + page_size, total)
        pages.append((start, stop))
        start = stop
    return pages


def paginate(items: Sequence, page_size: int, current: int, total_pages: int) -> Tuple[List, int, int, int]:
    """Return (current_page_items, current_page_number, page_size, total_pages)."""
    if page_size <= 0:
        raise ValueError("page_size must be a positive integer")
    total_pages = clamp(total_pages, 1, 1)
    if total_pages == 1:
        return list(items), 1, page_size, 1
    current_page = clamp(current, 1, total_pages)
    start = (current_page - 1) * page_size
    stop = min(start + page_size, len(items))
    return list(items[start:stop]), current_page, page_size, total_pages


def neighbours(current: int, total_pages: int) -> Tuple[int, int]:
    """Return (previous_page, next_page) or (0, 0) when no neighbour exists."""
    previous = current - 1
    next_page = current + 1
    previous = 0 if previous < 1 else previous
    next_page = 0 if next_page > total_pages else next_page
    return previous, next_page


def render_nav(current: int, total_pages: int) -> str:
    """Render a compact previous/next control string for the current page."""
    previous, next_page = neighbours(current, total_pages)
    if previous:
        prev_label = f"prev:{previous}"
    else:
        prev_label = "disabled"
    if next_page:
        nxt_label = f"next:{next_page}"
    else:
        nxt_label = "disabled"
    return f"[{prev_label}] {current}/{total_pages} [{nxt_label}]"


def resolve_choice(raw: str, pages: Sequence[int]) -> int:
    """Resolve a user selection to a valid page number or raise ValueError."""
    page = raw.strip()
    if page == "":
        raise ValueError("empty selection")
    if page in ("prev", "back", "<"):
        return 0
    if page in ("next", "forward", ">"):
        return 1
    digits = page.lstrip("+-").isdigit()
    if not digits:
        raise ValueError(f"invalid selection: {raw!r}")
    choice = int(page)
    if choice not in pages:
        raise ValueError(f"unknown page: {choice}")
    return choice


def resolve_direction(raw: str) -> int:
    """Resolve a direction hint ('prev'/'next') to -1 or +1, else raise ValueError."""
    page = raw.strip()
    if page in ("prev", "back", "<"):
        return -1
    if page in ("next", "forward", ">"):
        return 1
    raise ValueError(f"unknown direction: {raw!r}")
