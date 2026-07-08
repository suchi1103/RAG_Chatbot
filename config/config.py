# ==========================================================
# config/config.py
# Centralised configuration - reads from Streamlit Secrets
# ==========================================================

import streamlit as st

# ------ API KEYS ------
try:
    # This line safely looks for the key in your hidden secrets.toml file
    GROQ_API_KEY = st.secrets["GROQ_API_KEY"]
except KeyError:
    st.error("Error: GROQ_API_KEY is missing from your .streamlit/secrets.toml file!")
    GROQ_API_KEY = None

# ------ EMBEDDINGS ------
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# ------ TEXT SPLITING ------
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150

# ------ VECTOR STORE ------
VECTOR_DB_PATH = "vector_store/chroma_index"

# ------ LLM SETTINGS ------
LLM_MODEL = "llama-3.1-8b-instant"

