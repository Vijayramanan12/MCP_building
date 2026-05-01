import chromadb
from datetime import datetime

client = chromadb.PersistentClient(path="./Blink_Memory")

def _get_collection(user_id: str):
    return client.get_or_create_collection(name=f"user_{user_id}")

def add_memory(user_id: str, role: str, content: str):
    collection = _get_collection(user_id)
    timestamp = datetime.now().isoformat()
    collection.add(
        documents=[content],
        metadatas=[{"role": role, "timestamp": timestamp}],
        ids=[timestamp]
    )

def get_recent_memory(user_id: str, limit: int = 10):
    collection = _get_collection(user_id)
    count = collection.count()
    if count == 0:
        return []

    results = collection.get(
        limit=min(limit, count),
        include=["documents", "metadatas"]
    )
    messages = zip(results["documents"], results["metadatas"])
    sorted_messages = sorted(messages, key=lambda x: x[1]["timestamp"])
    return [{"role": meta["role"], "content": doc, "timestamp": meta["timestamp"]} for doc, meta in sorted_messages]

def search_memory(user_id: str, query: str, limit: int = 5):
    collection = _get_collection(user_id)
    if collection.count() == 0:
        return []

    results = collection.query(
        query_texts=[query],
        n_results=min(limit, collection.count()),
        include=["documents", "metadatas"]
    )
    return [{"role": meta["role"], "content": doc, "timestamp": meta["timestamp"]} for doc, meta in zip(results["documents"][0], results["metadatas"][0])]

def clear_memory(user_id: str):
    collection = _get_collection(user_id)
    all_ids = collection.get()["ids"]
    if all_ids:
        collection.delete(ids=all_ids)
