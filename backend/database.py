"""MongoDB Atlas persistence layer for interactive dashboard state."""
from __future__ import annotations

from pymongo import ASCENDING, MongoClient
from pymongo.collection import Collection
from pymongo.database import Database

from backend.config import (
    MONGODB_URI,
    MONGODB_DB,
    MONGODB_COLLECTION_ALERT_ACK,
    MONGODB_COLLECTION_ALERTS,
    MONGODB_COLLECTION_MAINTENANCE,
    MONGODB_COLLECTION_NOTES,
    MONGODB_COLLECTION_WATCHLIST,
    MONGODB_COLLECTION_ENGINES,
)

_client: MongoClient | None = None
_db: Database | None = None


def get_db() -> Database:
    global _client, _db

    if _db is not None:
        return _db

    if not MONGODB_URI:
        raise RuntimeError("MONGODB_URI is not set. Add it to the .env file.")

    _client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=10000)
    _db = _client[MONGODB_DB]
    return _db


def get_collection(name: str) -> Collection:
    return get_db()[name]


def init_db() -> None:
    db = get_db()
    db.command("ping")

    existing = set(db.list_collection_names())
    required = [
        MONGODB_COLLECTION_ENGINES,
        MONGODB_COLLECTION_WATCHLIST,
        MONGODB_COLLECTION_NOTES,
        MONGODB_COLLECTION_MAINTENANCE,
        MONGODB_COLLECTION_ALERTS,
        MONGODB_COLLECTION_ALERT_ACK,
    ]
    for c in required:
        if c not in existing:
            db.create_collection(c)

    db[MONGODB_COLLECTION_ENGINES].create_index([("engine_id", ASCENDING)], unique=True)
    db[MONGODB_COLLECTION_WATCHLIST].create_index([("engine_id", ASCENDING)], unique=True)
    db[MONGODB_COLLECTION_NOTES].create_index([("id", ASCENDING)], unique=True)
    db[MONGODB_COLLECTION_NOTES].create_index([("engine_id", ASCENDING), ("created_at", ASCENDING)])
    db[MONGODB_COLLECTION_MAINTENANCE].create_index([("id", ASCENDING)], unique=True)
    db[MONGODB_COLLECTION_MAINTENANCE].create_index([("engine_id", ASCENDING)])
    db[MONGODB_COLLECTION_ALERTS].create_index([("alert_id", ASCENDING)], unique=True)
    db[MONGODB_COLLECTION_ALERTS].create_index([("timestamp", ASCENDING)])
    db[MONGODB_COLLECTION_ALERT_ACK].create_index([("alert_id", ASCENDING)], unique=True)