"""sourcelease — expired pages cannot be cited."""
from __future__ import annotations


def store(db: dict, url: str, fetched_at: int, ttl_seconds: int, body: str) -> None:
    if not url.startswith("http://") and not url.startswith("https://"):
        raise ValueError("absolute http url required")
    if ttl_seconds <= 0:
        raise ValueError("ttl_seconds must be positive")
    if not body.strip():
        raise ValueError("body required")
    db[url] = {"fetched_at": fetched_at, "ttl_seconds": ttl_seconds, "body": body}


def citable(db: dict, url: str, now: int) -> bool:
    item = db[url]
    return now <= item["fetched_at"] + item["ttl_seconds"]


def cite(db: dict, url: str, now: int) -> str:
    if not citable(db, url, now):
        raise RuntimeError("lease expired")
    return db[url]["body"]
