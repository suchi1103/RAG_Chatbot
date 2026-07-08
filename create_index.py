# ======================================================================
# create_index.py
# ======================================================================

# ------ SYSTEM PATH PRIORITY ------------------------------------------
import os
import sys

# Get the path to your main 'RAG_Chatbot' root folder
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

# ------ LOCAL MODULE IMPORTS ------------------------------------------
from src.loader import load_and_process_pdf as load_pdf_documents
from src.splitter import split_documents
from src.embedding_model import get_embedding_model
from src.vector_database import create_vector_database
from src.utils import get_pdf_files

# ------ DATA PATH CONFIGURATION ---------------------------------------
PDF_FOLDER = "data/pdfs"

# ------ PIPELINE EXECUTION --------------------------------------------
if __name__ == "__main__":
    all_documents = []
    
    # Gather all PDF paths from the folder
    pdf_files = get_pdf_files(PDF_FOLDER)
    
    if not pdf_files:
        print(f"❌ Error: No PDF files found in '{PDF_FOLDER}'. Please add a file.")
        sys.exit(1)
        
    # Extract pages from all PDFs
    print(f"Found {len(pdf_files)} PDF file(s). Starting extraction....")
    for pdf in pdf_files:
        docs = load_pdf_documents(pdf)
        all_documents.extend(docs)
    
    print(f"Loded {len(all_documents)} total pages.")
    
    # Split the extracted pages into smaller chunks
    print("Splitting all documents into chunks...")
    chunks = split_documents(all_documents)
    print(f"Created {len(chunks)} text chunks.")
    
    # Initialize the embedding engine
    print("Initializing embedding model...")
    embeddings = get_embedding_model()
    
    # Build and save the chroma database files
    print("Writing data chroma database...")
    create_vector_database(chunks, embeddings)
    
    print("✅ Chroma Index Created Successfully!")
    
        
    
