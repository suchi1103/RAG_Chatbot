# ======================================================================
# src/vector_database.py
# ======================================================================

#  ------ SYSTEM PATH PRIORITHY ----------------------------------------
import os
import sys

# Get the path to your main 'RAG_Chatbot' root folder
current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
sys.path.insert(0, root_dir)

# ------ CHROMA DATABASE IMPORT ----------------------------------------
# Replace the old community import with this line
from langchain_chroma import Chroma



# ------ CONFIG MODULE IMPORT ------------------------------------------
from config.config import VECTOR_DB_PATH

# ------ LOAD EXISTING DATABASE ----------------------------------------
def load_vector_database(embeddings):
    vectordb = Chroma (
        persist_directory = VECTOR_DB_PATH,
        embedding_function = embeddings
    )
    return vectordb

# ------ CREATE DATABASE FROM CHUNKS -----------------------------------
def create_vector_database(chunks, embeddings):
    vectordb = Chroma.from_documents(
        documents = chunks,
        embedding = embeddings,
        persist_directory = VECTOR_DB_PATH
    )
    return vectordb

# ------ CHECK IF DATABASE EXISTS --------------------------------------
def vector_db_exists():
    return os.path.exists(
        VECTOR_DB_PATH
        )