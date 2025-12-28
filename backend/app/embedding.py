# backend/app/embedding.py
import os
import typing

_OPENAI_KEY = os.environ.get("OPENAI_API_KEY")

def embed_with_openai(text: str) -> typing.List[float]:
    """
    Use OpenAI embeddings (openai package). Requires OPENAI_API_KEY env var.
    """
    try:
        import openai
    except ImportError as e:
        raise RuntimeError("openai package not installed. pip install openai") from e

    if not _OPENAI_KEY:
        raise RuntimeError("OPENAI_API_KEY not set in environment")

    openai.api_key = _OPENAI_KEY

    # Note: model name may vary by availability; adjust if needed
    model = os.environ.get("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small")
    resp = openai.Embedding.create(model=model, input=text)
    return resp["data"][0]["embedding"]


def embed_with_transformer(text: str) -> typing.List[float]:
    """
    Use sentence-transformers fallback (local). Requires sentence-transformers & torch.
    """
    try:
        from sentence_transformers import SentenceTransformer
    except ImportError as e:
        raise RuntimeError(
            "sentence-transformers not installed. pip install sentence-transformers torch"
        ) from e

    # small model for speed
    model_name = os.environ.get("SENTENCE_TRANSFORMER_MODEL", "all-MiniLM-L6-v2")
    model = SentenceTransformer(model_name)
    emb = model.encode([text], convert_to_numpy=True)[0]
    return emb.tolist()


def embed_text(text: str) -> typing.List[float]:
    """
    Unified embedding API used by the rest of the app.
    Tries OpenAI first (if OPENAI_API_KEY present), else uses sentence-transformers.
    """
    if _OPENAI_KEY:
        return embed_with_openai(text)
    else:
        return embed_with_transformer(text)
