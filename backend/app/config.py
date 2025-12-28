import os

# Weaviate
WEAVIATE_HOST = os.getenv("WEAVIATE_HOST", "localhost")
WEAVIATE_PORT = int(os.getenv("WEAVIATE_PORT", "8080"))
WEAVIATE_COLLECTION = os.getenv("WEAVIATE_COLLECTION", "ChatbotKB")

# Cohere
COHERE_API_KEY = os.getenv("COHERE_API_KEY", "")
COHERE_LLM = os.getenv("COHERE_LLM", "command-rplus-2024-11-22")  # example name; change as needed
COHERE_EMBED_MODEL = os.getenv("COHERE_EMBED_MODEL", "embed-multilingual-v3")

# Search / caching settings
HYBRID_ALPHA = float(os.getenv("HYBRID_ALPHA", "0.5"))
TOP_K = int(os.getenv("TOP_K", "4"))
SIMILARITY_MIN_SCORE = float(os.getenv("SIMILARITY_MIN_SCORE", "0.15"))
