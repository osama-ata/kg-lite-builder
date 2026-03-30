import os
from pathlib import Path
import requests
import streamlit as st

# Streamlit UI for uploading a file and triggering /extract in kg-lite FastAPI
# Usage:
# 1) Run your backend: uv run uvicorn score:app --reload
# 2) Run this UI: streamlit run streamlit_app.py

st.set_page_config(page_title="KG Lite Uploader", layout="centered")

st.title("KG Lite File to Knowledge Graph")
st.markdown(
    "Upload a local file and convert it into the knowledge graph using the kg-lite backend API."
)

api_base_url = st.text_input("Backend API base URL", "http://127.0.0.1:8001")

st.markdown("### Neo4j credentials (required for /extract)")
neo4j_uri = st.text_input("neo4j URI", "neo4j://localhost:7687")
neo4j_user = st.text_input("neo4j username", "neo4j")
neo4j_password = st.text_input("neo4j password", "password123", type="password")
neo4j_database = st.text_input("neo4j database", "neo4j")
user_email = st.text_input("user email", "user@example.com")

st.markdown("### Chunk settings (optional)")
token_chunk_size = st.number_input(
    "token chunk size", min_value=100, max_value=10000, value=1000
)
chunk_overlap = st.number_input("chunk overlap", min_value=0, max_value=500, value=50)

st.markdown("### Upload file for conversion")
uploaded_file = st.file_uploader("Select a file", type=["txt", "md", "pdf", "docx"])

if uploaded_file:
    file_name = Path(uploaded_file.name).name
    save_dir = Path("merged_files")
    save_dir.mkdir(parents=True, exist_ok=True)
    save_path = save_dir / file_name

    with open(save_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success(f"Saved uploaded file to {save_path}")

    if st.button("Convert to KG"):
        extract_url = f"{api_base_url.rstrip('/')}/extract"
        payload = {
            "uri": neo4j_uri,
            "userName": neo4j_user,
            "password": neo4j_password,
            "database": neo4j_database,
            "email": user_email,
            "source_type": "local file",
            "file_name": file_name,
            "model": "all-minilm",
            "embedding_provider": "ollama",
            "embedding_model": "all-minilm",
            "token_chunk_size": token_chunk_size,
            "chunk_overlap": chunk_overlap,
        }

        try:
            with st.spinner("Calling kg-lite backend extract endpoint..."):
                response = requests.post(extract_url, data=payload)
            response.raise_for_status()
            st.success("Response received from backend")
            st.json(response.json())
        except requests.exceptions.RequestException as err:
            st.error(f"Request failed: {err}")
            if hasattr(err, "response") and err.response is not None:
                try:
                    st.json(err.response.json())
                except Exception:
                    st.write(err.response.text)

st.markdown("---")
st.write(
    "If you want to go through /url/scan instead, you can use this backend endpoint manually until source_type=web is handled by code."
)
