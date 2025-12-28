import os
from .weaviate_client import get_client
from .config import WEAVIATE_COLLECTION
from weaviate.collections.classes.config import ConsistencyLevel

def ingest_documents_from_folder(folder_path: str, source_prefix: str = "doc") -> int:
    c = get_client()
    col = c.collections.get(WEAVIATE_COLLECTION)

    files = []
    for root, _, filenames in os.walk(folder_path):
        for fname in filenames:
            if fname.lower().endswith((".txt", ".md")):
                files.append(os.path.join(root, fname))

    count = 0
    with col.batch.dynamic() as batch:
        for path in files:
            with open(path, "r", encoding="utf-8") as f:
                text = f.read().strip()
                if not text:
                    continue
                batch.add_object(properties={"text": text, "source": f"{source_prefix}:{os.path.basename(path)}", "role": "source"}, consistency_level=ConsistencyLevel.ALL)
                count += 1

    return count
