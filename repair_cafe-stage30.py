# === Stage 30: Рекомендации ===
# Project: RepairCafe
from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any


@dataclass
class Ticket:
    id: int
    device: str
    fault: str
    master: Optional[str] = None
    date: Optional[str] = None
    state: str = "open"


@dataclass
class SparePart:
    id: int
    name: str
    stock: int = 0


@dataclass
class RepairResult:
    ticket_id: int
    status: str
    notes: str = ""


def recommend_next_action(
    tickets: List[Ticket],
    spares: List[SparePart],
    results: List[RepairResult],
    spares_by_name: Dict[str, List[SparePart]],
) -> List[Dict[str, Any]]:
    """Recommend the next action for each ticket based on the current state.

    The recommendation is derived purely from the data passed in:
    - open tickets without an assigned master are flagged for assignment;
    - open tickets whose assigned master is free are flagged for dispatch;
    - open tickets that need a part but the part is out of stock are
      flagged for procurement;
    - tickets with no result are flagged for closing once repaired.
    """
    free_masters = {t.master for t in tickets if t.master and t.state == "open"}
    actions: List[Dict[str, Any]] = []

    for ticket in tickets:
        if ticket.state != "open":
            continue

        needs_part = bool(ticket.fault and ticket.fault.lower() in ("broken", "missing"))
        part_name = ticket.fault.lower()
        available = (spares_by_name.get(part_name) or []) and any(
            p.stock > 0 for p in spares_by_name.get(part_name, [])
        )

        if not ticket.master:
            actions.append(
                {
                    "ticket_id": ticket.id,
                    "action": "assign_master",
                    "priority": "high",
                    "reason": "open ticket without a master",
                }
            )
            continue

        if ticket.master not in free_masters:
            actions.append(
                {
                    "ticket_id": ticket.id,
                    "action": "reassign_master",
                    "priority": "medium",
                    "reason": "assigned master is not free",
                }
            )
            continue

        if needs_part and not available:
            actions.append(
                {
                    "ticket_id": ticket.id,
                    "action": "procure_part",
                    "priority": "high",
                    "reason": "required part is out of stock",
                }
            )
            continue

        if not any(r.ticket_id == ticket.id for r in results):
            actions.append(
                {
                    "ticket_id": ticket.id,
                    "action": "close_ticket",
                    "priority": "low",
                    "reason": "no repair result recorded yet",
                }
            )

    return actions


def summarize_workload(tickets: List[Ticket]) -> Dict[str, int]:
    """Summarize how many open tickets each master currently carries."""
    workload: Dict[str, int] = {}
    for ticket in tickets:
        if ticket.state != "open" or not ticket.master:
            continue
        workload[ticket.master] = workload.get(ticket.master, 0) + 1
    return workload


def top_faults(tickets: List[Ticket], limit: int = 5) -> List[Dict[str, Any]]:
    """Return the most frequent fault descriptions among open tickets."""
    counts: Dict[str, int] = {}
    for ticket in tickets:
        if ticket.state != "open" or not ticket.fault:
            continue
        counts[ticket.fault] = counts.get(ticket.fault, 0) + 1
    ordered = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    return [{"fault": f, "count": c} for f, c in ordered[:limit]]
