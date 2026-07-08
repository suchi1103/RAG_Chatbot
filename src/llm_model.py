# ======================================================================
# src/llm_model.py 
# ======================================================================

# ------ SYSTEM PATH PRIORUTY ------------------------------------------
import os
import sys

# Get the path to your main 'RAG_Chatbot' root folder
current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
sys.path.insert(0, root_dir)

# ------ CORE LLM IMPORTS ---------------------------------------------
from langchain_groq import ChatGroq

# ------ CONFIG MODULE IMPORT -----------------------------------------
from config.config import (
    GROQ_API_KEY,
    LLM_MODEL
)

# ------ LLM INITIALIZATION FUNCTION -----------------------------------
def get_llm():
    llm = ChatGroq(
        model = LLM_MODEL,
        GROQ_API_KEY = GROQ_API_KEY,
        temperature = 0.2
    )
    return llm  
    