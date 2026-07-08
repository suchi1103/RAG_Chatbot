# ===================================================================
# src/loader.py
# ===================================================================

# ------ FORCE LOCAL PATH PRIORITY (MUST BE AT THE VERY TOP) -----
import os
import sys

# Get the directory where loader.py lives
current_dir = os.path.dirname(os.path.abspath(__file__))
# Force Python to check the src folder and the root folder for imports
sys.path.insert(0, current_dir)
sys.path.insert(0, os.path.dirname(current_dir))

# ------ STANDARD IMPORTS --------------------------------------------
from langchain_community.document_loaders import PyPDFLoader

# ------ CORE LOADER FUNCTION -----------------------------------------
def load_and_process_pdf(pdf_path):
    # This function now has only ONE simple job: load the PDF pages
    print(f"Loading PDF from: {pdf_path}")
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()
    print(f"Loaded {len(documents)} pages.")
    
    # Returns the raw pages as a clean list to your create_index.py assembly line
    return documents

