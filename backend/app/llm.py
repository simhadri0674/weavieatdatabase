import os
import cohere
from .config import COHERE_API_KEY, COHERE_LLM, COHERE_EMBED_MODEL

_co = None
def client():
    global _co
    if _co is None:
        if not COHERE_API_KEY:
            raise RuntimeError("COHERE_API_KEY not set in environment")
        _co = cohere.Client(COHERE_API_KEY)
    return _co

def embed_text(texts):
    """Return embedding vectors for a list of texts using Cohere embed-multilingual-v3"""
    c = client()
    resp = c.embeddings.create(model=COHERE_EMBED_MODEL, texts=texts)
    # resp.embeddings is a list of lists (vectors)
    return resp.embeddings

def generate_reply(prompt, max_tokens=512, temperature=0.3):
    """Use Cohere Command-R+ (or configured LLM) to generate a reply. Prompt should be a string."""
    c = client()
    # We build a simple prompt-based call; adjust as Cohere docs recommend
    resp = c.generate(model=COHERE_LLM, prompt=prompt, max_tokens=max_tokens, temperature=temperature, return_likelihood=False)
    # cohere generate returns .generations list; join texts
    text = "\n".join([g.text for g in resp.generations]).strip()
    return text
