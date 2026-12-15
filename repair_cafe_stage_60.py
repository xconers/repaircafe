# === Stage 60: Кэш отчётов ===
# Project: RepairCafe
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Callable, Hashable, Tuple
from datetime import datetime


@dataclass
class RepairRequest:
    device: str
    fault: str
    master: Optional[str] = None
    date: Optional[datetime] = None


@dataclass
class SparePart:
    name: str
    price: float = 0.0
    stock: int = 0


class ReportCache:
    def __init__(self):
        self._cache: Dict[Hashable, Tuple] = {}
        self._ttl: Dict[Hashable, datetime] = {}
        self._default_ttl = 300
        self._hit_count = 0
        self._miss_count = 0
        self._max_entries = 1000

    def set_ttl(self, seconds: int) -> None:
        self._default_ttl = max(1, int(seconds))

    def get(self, key: Hashable) -> Optional[Tuple]:
        if key in self._cache:
            self._miss_count += 1
            now = datetime.now()
            if now - self._ttl.get(key, now) <= timedelta(seconds=self._default_ttl):
                self._hit_count += 1
                return self._cache[key]
            else:
                self._evict(key)
                self._miss_count += 1
        return None

    def get_or_compute(self, key: Hashable, compute_fn: Callable[[], Tuple]) -> Tuple:
        cached = self.get(key)
        if cached is not None:
            return cached
        value = compute_fn()
        self._store(key, value)
        return value

    def _store(self, key: Hashable, value: Tuple) -> None:
        self._cache[key] = value
        self._ttl[key] = datetime.now()
        if len(self._cache) > self._max_entries:
            self._evict_oldest()

    def _evict(self, key: Hashable) -> None:
        if key in self._cache:
            del self._cache[key]
            self._ttl.pop(key, None)

    def _evict_oldest(self) -> None:
        oldest = min(
            self._ttl.keys(),
            key=lambda k: self._ttl[k],
        )
        self._evict(oldest)

    def invalidate(self, key: Hashable) -> None:
        self._evict(key)

    def invalidate_all(self) -> None:
        self._cache.clear()
        self._ttl.clear()

    def clear(self) -> None:
        self._cache.clear()
        self._ttl.clear()

    @property
    def size(self) -> int:
        return len(self._cache)

    @property
    def hit_rate(self) -> float:
        total = self._hit_count + self._miss_count
        if total == 0:
            return 0.0
        return self._hit_count / total
