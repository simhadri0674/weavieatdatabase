# backend/app/weaviate_client.py
import os
from typing import Optional
from weaviate import WeaviateClient
from weaviate.connect import ConnectionParams
from weaviate.classes.config import Property, DataType, Configure

from .config import WEAVIATE_HOST, WEAVIATE_PORT, WEAVIATE_COLLECTION

_client: Optional[WeaviateClient] = None


def get_client() -> WeaviateClient:
    """
    Returns a connected WeaviateClient (v4). Ensures collection exists.
    """
    global _client
    if _client is not None:
        return _client

    # Build connection params (v4 style)
    connection = ConnectionParams.from_params(
        http_host=WEAVIATE_HOST,
        http_port=WEAVIATE_PORT,
        http_secure=False,
        grpc_host=WEAVIATE_HOST,
        grpc_port=50051,
        grpc_secure=False,
    )

    _client = WeaviateClient(connection)

    # Try connecting and check liveness
    try:
        _client.connect()
        if not _client.is_live() or not _client.is_ready():
            raise RuntimeError(f"Weaviate at {WEAVIATE_HOST}:{WEAVIATE_PORT} is not ready")
    except Exception as e:
        print(f"[ERROR] Weaviate connection failed at {WEAVIATE_HOST}:{WEAVIATE_PORT}: {e}")
        _client = None
        raise RuntimeError("Cannot connect to Weaviate. Make sure it is running.") from e

    # Ensure collection / class exists
    try:
        if not _client.collections.exists(WEAVIATE_COLLECTION):
            print(f"[INFO] Creating collection/class: {WEAVIATE_COLLECTION}")
            _client.collections.create(
                name=WEAVIATE_COLLECTION,
                properties=[
                    Property(name="text", data_type=DataType.TEXT),
                    Property(name="source", data_type=DataType.TEXT),
                    Property(name="role", data_type=DataType.TEXT),
                ],
                vectorizer_config=Configure.Vectorizer.none(),  # We provide vectors manually
            )
    except Exception as e:
        print(f"[ERROR] Failed to create or verify collection '{WEAVIATE_COLLECTION}': {e}")
        _client = None
        raise RuntimeError(f"Cannot create or access collection {WEAVIATE_COLLECTION}") from e

    print(f"[INFO] Connected to Weaviate at {WEAVIATE_HOST}:{WEAVIATE_PORT} successfully")
    return _client


def close_client():
    """
    Closes the Weaviate client connection.
    """
    global _client
    if _client:
        try:
            _client.close()
            print("[INFO] Weaviate client closed successfully")
        except Exception as e:
            print(f"[WARNING] Failed to close Weaviate client: {e}")
        finally:
            _client = None
