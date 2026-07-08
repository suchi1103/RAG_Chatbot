# ======================================================================
# src/prompt_template.py
# ======================================================================

# ------ SYSTEM PATH PRIORITY ------------------------------------------
import os
import sys

# Get the path to your main 'RAG_Chatbot root folder
current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
sys.path.insert(0, root_dir)

# ------ CORE PROMPT IMPORTS -------------------------------------------
from langchain_core.prompts import PromptTemplate

# ------ PROMPT GENERATION FUNCTION ------------------------------------
def get_prompt_template():
    
    template = """You are helpful AI assistant.
    
    Use only the provided context to answer the user's question.
    
    If the answer is unavailable, say:
    'I could not find the answer in the provided documents.'
    
    
    ----------------------------
    
    
    Context:
    {context}
    
    
    -----------------------------
    
    
    Question:
    {question}
    
    
    -----------------------------
    
    Answer:
    """
    
    
    prompt = PromptTemplate(
        input_variables = ["context", "question"],
        template = template 
    )
    return prompt