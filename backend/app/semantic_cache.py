# backend/app/semantic_cache.py
from typing import List, Dict, Any
from .weaviate_client import get_client
from .config import WEAVIATE_COLLECTION
from .embedding import embed_text
from .llm import generate_reply

def upsert_text(text: str, source: str = "LLM", role: str = "assistant") -> dict:
    """
    Insert text into Weaviate collection with vector.
    """
    try:
        if not text.strip():
            print("[WARNING] empty text, skipping upsert")
            return {}

        client = get_client()
        collection = client.collections.get(WEAVIATE_COLLECTION)
        vectors = embed_text([text])

        if not vectors or len(vectors) == 0:
            print("[WARNING] embedding failed, skipping upsert")
            return {}

        vector = vectors[0]

        props = {"text": text, "source": source, "role": role}
        resp = collection.data.create(properties=props, vector=vector)
        return resp

    except Exception as e:
        print("[ERROR] upsert_text failed:", e)
        return {}


def search(query: str, k: int = 5, alpha: float = 0.5) -> List[Dict[str, Any]]:
    """
    Perform hybrid search in Weaviate.
    Returns list of hits with text, source, role, score.
    """
    client = get_client()
    collection = client.collections.get(WEAVIATE_COLLECTION)

    vector_list = embed_text([query])
    if not vector_list or len(vector_list) == 0:
        print("[WARNING] embedding failed for query, returning empty results")
        return []

    vector = vector_list[0]
    try:
        resp = collection.query.hybrid(query=query, vector=vector, limit=k, alpha=alpha)
        resp_dict = resp.to_dict() if hasattr(resp, "to_dict") else resp

        hits = []
        results = resp_dict.get("data", {}).get("Get", {}).get(WEAVIATE_COLLECTION, [])
        for item in results:
            props = item.get("_additional", {}).get("properties", {})
            score = item.get("_additional", {}).get("score")
            hits.append({
                "text": props.get("text"),
                "source": props.get("source"),
                "role": props.get("role"),
                "score": score,
                "raw": item
            })
        return hits

    except Exception as e:
        print("[ERROR] Weaviate search failed:", e)
        return []
