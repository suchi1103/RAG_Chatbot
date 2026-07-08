# ======================================================================
# src/rag_pipeline.py
# ======================================================================

# ------ IMPORT LIBRARIES ----------------------------------------------
import os
import sys
import glob
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq


# ------ CORE PIPELINE FUNCTION DEFINITION (REQUIRED FOR STREAMLIT) -------

def run_rag_pipeline(pdf_path, user_query):
    """
    This function is called directly by app.py.
    It takes the pdf_path and user_query from the web screen.
    """
    # Use the folder path passed from app.py
    pdf_paths = glob.glob(os.path.join(pdf_path, "*.pdf"))

    documents = []
    print(f"⏳ Scanning for PDFs in: {pdf_path}...")

    for pdf in pdf_paths:
        try:
            loader = PyPDFLoader(pdf)
            loaded_docs = loader.load()
            documents.extend(loaded_docs)
            print(f"✅ Loaded {len(loaded_docs)} pages from: {os.path.basename(pdf)}")
        except Exception as e:
            print(f"❌ Error loading {os.path.basename(pdf)}: {str(e)}")

    if not documents:
        raise ValueError(f"❌ Error: No PDF files were found or loaded in folder: {pdf_path}")

    print(f"📊 Total pages extracted successfully: {len(documents)}")

    # ------ SPLIT DOCUMENTS INTO CHUNKS -----------------------------------
    print("⏳ Splitting documents into text chunks...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150
    )

    chunks = text_splitter.split_documents(documents)
    print(f"✅ Created {len(chunks)} text chunks successfully.")

    # ------ CREATE EMBEDDING MODEL ----------------------------------------
    print("⏳ Initializing Hugging Face embedding model...")
    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # ------ STORE CHUNKS IN CHROMA VECTOR DATABASE ------------------------
    print("⏳ Writing data into Chroma vector database...")
    vector_db = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory="./chroma_db"
    )
    print("✅ Chroma Index Created Successfully!")

    # ------ CONVERT QUERY TO EMBEDDING & SIMILARITY SEARCH ----------------
    retriever = vector_db.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 5}
    )

    # Uses the user_query typed into Streamlit web page
    relevant_docs = retriever.invoke(user_query)

    # ------ PREPARE RETRIEVED CONTEXT -------------------------------------
    context = "\n\n".join(
        [doc.page_content for doc in relevant_docs]
    )

    # ------ PROMPT TEMPLATE -----------------------------------------------
    prompt_template = PromptTemplate(
        input_variables=["context", "question"],
        template="""
You are a helpful AI assistant.

Use the provided context to answer the question accurately.
If the answer is not available in the context, say:
"I could not find the answer in the provided documents."

Context:
{context}

Question:
{question}

Answer:
"""
    )

    final_prompt = prompt_template.format(
        context=context,
        question=user_query
    )

    # ------ INITIALIZE GROQ LLM (LLAMA 3) ---------------------------------
    from config.config import GROQ_API_KEY
    llm = ChatGroq(
        model="llama-3.1-8b-instant",          
        temperature=0.2
    )

    # ------ GENERATE FINAL ANSWER -----------------------------------------
    print("⏳ Querying Groq LLaMA 3 model...")
    response = llm.invoke(final_prompt)
    
    # Return the clean text back to Streamlit web window
    return response.content

# ------ LOCAL TEST RUN SETUP (ONLY RUNS DIRECTLY IN TERMINAL) --------

if __name__ == "__main__":
    # This block only executes if you run this file directly via python src/rag_pipeline.py
    test_path = r"C:/Users/Suchitra T S/AI Project Code/AI Client/RAG_Chatbot/data/pdfs"
    query = input("Enter your question: ")
    try:
        ans = run_rag_pipeline(pdf_path=test_path, user_query=query)
        print("\n" + "=" * 50)
        print("🧠 RAG RESPONSE")
        print("=" * 50)
        print(ans)
    except Exception as e:
        print(f"❌ Test Failed: {str(e)}")

