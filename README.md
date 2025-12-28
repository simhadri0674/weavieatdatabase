# Weaviate + Cohere Chatbot (Command-R+ & embed-multilingual-v3)


This project contains a FastAPI backend and a Streamlit frontend.

## Quickstart

1. Copy backend/app/config.py and set environment variables (COHERE_API_KEY, etc.) or export them in your shell:

```bash
export COHERE_API_KEY=your_key_here
export WEAVIATE_HOST=localhost
export WEAVIATE_PORT=8080
```

2. Start Weaviate (recommended: docker-compose in project root):

```bash
docker-compose up -d
```

3. Install backend deps and run backend:

```bash
cd backend
python -m pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

4. Run Streamlit frontend:

```bash
cd frontend
streamlit run streamlit_app.py
```

Notes:
- The backend uses Cohere for both embeddings (embed-multilingual-v3) and LLM (Command-R+). Ensure your Cohere plan supports the chosen models.
- Adjust COHERE_LLM name in backend/app/config.py if Cohere model names differ.
"# weavieatdatabase" 
