# ======================================================================
# src/embedding.py
# ======================================================================

# ------ SYSTEM PATH PRIORITY ------------------------------------------
import os
import sys

# Get the path to uour main 'RAG_Chatbot' root folder
current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
sys.path.insert(0, root_dir)

# ----- CORE EMBEDDING IMPORT ------------------------------------------
from langchain_huggingface import HuggingFaceEmbeddings

# ------ CONFIG MODULE IMPORT ------------------------------------------
from config.config import EMBEDDING_MODEL

# ------ EMBEDDING FUNCTION --------------------------------------------
def get_embedding_model():
    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL
    )
    return embeddings
