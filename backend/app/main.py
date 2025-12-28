# backend/app/main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from .semantic_cache import upsert_text, search
from .llm import generate_reply

app = FastAPI(title="Weaviate RAG Chatbot")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    user_input: str

class ChatResponse(BaseModel):
    answer: str
    cached_context: list

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    user_text = req.user_input

    cached_context = []
    prompt_sections = ["You are a helpful assistant. Use context to answer succinctly."]
    # 1️⃣ Search vector DB
    try:
        results = search(user_text, k=5)
    except Exception as e:
        print("Search error:", e)
        results = []


    for r in results:
        if r.get("text"):
            cached_context.append(r)
            source = r.get("source") or "Weaviate"
            role = r.get("role") or "assistant"
            prompt_sections.append(f"Source: {source} | Role: {role}\n{r.get('text')}")

    prompt_sections.append(f"User: {user_text}")
    prompt = "\n\n---\n\n".join(prompt_sections) + "\n\nAssistant:"

    # 2️⃣ Generate LLM reply
    try:
        answer = generate_reply(prompt)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"LLM error: {e}")

    # 3️⃣ Upsert assistant response into vector DB
    try:
        upsert_text(answer, source="LLM", role="assistant")
    except Exception as e:
        print("Upsert failed:", e)

    return {"answer": answer, "cached_context": cached_context}
