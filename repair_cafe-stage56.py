# === Stage 56: Тесты запросов ===
# Project: RepairCafe
from typing import List, Callable, Dict, Any

def filter_requests(requests: List[Dict[str, Any]],
                    predicate: Callable[[Dict[str, Any]], bool]) -> List[Dict[str, Any]]:
    return [r for r in requests if predicate(r)]

def sort_requests(requests: List[Dict[str, Any]],
                  key: str,
                  reverse: bool = False) -> List[Dict[str, Any]]:
    return sorted(requests, key=lambda r: r.get(key), reverse=reverse)

def search_requests(requests: List[Dict[str, Any]],
                    term: str,
                    fields: List[str]) -> List[Dict[str, Any]]:
    term = term.lower()
    return [r for r in requests if any(term in str(r.get(f, "")).lower() for f in fields)]

def filter_and_sort(requests: List[Dict[str, Any]],
                    predicate: Callable[[Dict[str, Any]], bool],
                    key: str,
                    reverse: bool = False) -> List[Dict[str, Any]]:
    return sort_requests(filter_requests(requests, predicate), key, reverse)

def search_and_sort(requests: List[Dict[str, Any]],
                    term: str,
                    fields: List[str],
                    key: str,
                    reverse: bool = False) -> List[Dict[str, Any]]:
    return sort_requests(search_requests(requests, term, fields), key, reverse)
