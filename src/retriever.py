# ======================================================================
# src/retriever.py
# ======================================================================

# ------ SYSTEM PATH PRIORITY ------------------------------------------
import os
import sys

# Get the path to your main 'RAG_Chatbot' root folder
current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
sys.path.insert(0, root_dir)

# ------ RETRIEVER FUNCTION --------------------------------------------
def retriever_relevsnt_chunks(vectordb, query, k=3):
    # Removed "query=" keyword to match Langchain standard layout
    documents = vectordb.similarity_search(
        query,
        k=k
    )
    return documents