import streamlit as st
import requests
import time

BACKEND_URL = st.secrets.get("backend_url", "http://localhost:8000")

st.set_page_config(page_title="Weaviate + Cohere Chatbot", layout="centered")

st.title("Weaviate + Cohere Chatbot (Streamlit)")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.form("chat_form", clear_on_submit=True):
    user_input = st.text_area("Ask your query", value="", height=120)
    submitted = st.form_submit_button("Send")

if submitted and user_input.strip():
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.spinner("Thinking..."):
        try:
            resp = requests.post(f"{BACKEND_URL}/chat", json={"user_input": user_input}, timeout=120)
            resp.raise_for_status()
            data = resp.json()
            assistant_text = data.get("answer")
            st.session_state.messages.append({"role": "assistant", "content": assistant_text})

            cached = data.get("cached_context", [])
            if cached:
                st.markdown("**Retrieved context (from semantic cache):**")
                for c in cached:
                    st.markdown(f"- **{c.get('source')}** ({c.get('role')}): {c.get('text')[:300]}...")

        except Exception as e:
            st.error(f"Error contacting backend: {e}")

for msg in reversed(st.session_state.messages):
    if msg["role"] == "assistant":
        st.markdown(f"**Assistant:** {msg['content']}")
    else:
        st.markdown(f"**You:** {msg['content']}")
