# backend/app/rag_local.py
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Use absolute path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # points to backend/
DATA_FOLDER = os.path.join(BASE_DIR, "data")
# Load all documents into memory
def load_documents():
    docs = []
    files = []

    if not os.path.exists(DATA_FOLDER):
        print(f"[WARNING] Data folder does not exist: {DATA_FOLDER}")
        return docs, files
    

    for filename in os.listdir(DATA_FOLDER):
        filepath = os.path.join(DATA_FOLDER, filename)
        if os.path.isfile(filepath):
            with open(filepath, "r", encoding="utf-8") as f:
                text = f.read()
                docs.append(text)
                files.append(filename)
    return docs, files

# Search the folder for top-k relevant docs
def search_folder(query, top_k=3):
    docs, files = load_documents()
    if not docs:
        return []

    # Compute TF-IDF vectors
    vectorizer = TfidfVectorizer(stop_words="english")
    vectors = vectorizer.fit_transform(docs + [query])
    query_vec = vectors[-1]  # last row is the query
    doc_vecs = vectors[:-1]

    # Compute cosine similarity
    similarities = cosine_similarity(query_vec, doc_vecs).flatten()
    top_indices = similarities.argsort()[::-1][:top_k]

    results = []
    for idx in top_indices:
        results.append({
            "filename": files[idx],
            "text": docs[idx],
            "score": float(similarities[idx])
        })
    return results
