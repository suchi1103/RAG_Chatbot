# ===========================================================
# src/splitter.py
# ===========================================================

# ------ SYSTEM PATH PRIORITY -------------------------------
import os
import sys

# Get the path to your main 'RAG_Chatbot' root folder
current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
sys.path.insert(0, root_dir)

# ------ CORRECT SPLITTER IMPORT -----------------------------------
from langchain_text_splitters import RecursiveCharacterTextSplitter

# ------ CONFIG MODULE IMPORT ---------------------------------------
from config.config import (
    CHUNK_SIZE,
    CHUNK_OVERLAP
)

# ------ SPLITTING FUNCTION -----------------------------------------
def split_documents(documents):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size = CHUNK_SIZE,
        chunk_overlap = CHUNK_OVERLAP
    )
    
    chunks = text_splitter.split_documents(documents)
    return chunks