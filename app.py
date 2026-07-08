# ======================================================================
#                STREAMLIT GRAPHICAL USER INTERFACE
# ======================================================================

import os
import sys

#  Add these 2 lines at the very top of your app.py file
os.environ["STREAMLIT_SERVER_FILE_WATCHER_TYPE"] = "none"
os.environ["STREAMLIT_SERVER_ENABLE_FILE_WATCHER"] = "false"

# Maintain search tree path configurations
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

import streamlit as st 
from src.rag_pipeline import run_rag_pipeline

# ------ PAGE STYLING LAYOUT -------------------------------------------
st.set_page_config(
    page_title="RAG PDF Chatbot",
    page_icon="📄",
    layout="wide"
)

# Custom injection for professional appearance
st.markdown("""
<style>
.main-title {
    text-align: center;
    font-size: 40px;
    font-weight: bold;
    color: #1E88E5;
}

.sub-title {
    text-align: center;
    font-size: 18px;
    color: gray;
}

.answer-box {
    background-color: #f7f7f7;
    padding: 15px;
    border-radius: 10px;
    border-left: 5px solid #1E88E5;
    color: black;
}
</style>
""", unsafe_allow_html=True)

# ------ APP WEB HEADER BAR --------------------------------------------
st.markdown('<p class="main-title">📄 RAG PDF Chatbot</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Ask questions from your PDF documents using Groq LLaMA 3 and ChromaDB</p>', unsafe_allow_html=True)
st.divider()

# ------ SIDEBAR INFORMATION CARD --------------------------------------
with st.sidebar:
    st.header("📌 Project Details")
    st.markdown("""
### Technologies Used
- LangChain Framework
- ChromaDB Vector Storage
- HuggingFace Models
- Groq Cloud API
- LLaMA 3 Core
- Streamlit Server Dashboard

### Engineering Flow
1. **Document Input:** Loading PDF files
2. **Indexing Block:** Matrix Processing via Embeddings
3. **Storage Vault:** Vector Database Search Core
4. **Context Pipeline:** Token Query Map Generation
""")
    st.info("Ensure your database files are saved inside the 'data' directory folder layout structure.")

# ------ HISTORICAL DATA CONTAINER -------------------------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ------ CENTRAL USER INPUT SECTION ------------------------------------
user_query = st.text_area(
    label="Ask Your Question Directly to the PDF Documents Below:",
    height=120,
    placeholder="Type something clear here..."
)

# ------ SUBMISSION TRIGGER MECHANISM ---------------------------------
if st.button("🚀 Generate Answer", use_container_width=True):
    if not user_query.strip():
        st.warning("Please enter a valid text question into the input field container.")
    else:
        with st.spinner("Processing documents and computing answer profile..."):
            try:
                # Dynamic link pointing directly to your local system folder address
                system_data_path = r"C:/Users/Suchitra T S/AI Project Code/AI Client/RAG_Chatbot/data/pdfs"
                
                # Fetch result back directly from pipeline backend
                answer_result = run_rag_pipeline(
                    pdf_path=system_data_path,
                    user_query=user_query
                )

                # Store into runtime dictionary map array
                st.session_state.chat_history.append(
                    {
                        "question": user_query,
                        "answer": answer_result
                    }
                )
            except Exception as system_error:
                st.error(f"Execution Error Caught: {str(system_error)}")

# ------ DISPLAY CURRENT RECORD CONTAINER ------------------------------
if len(st.session_state.chat_history) > 0:
    latest_chat = st.session_state.chat_history[-1]
    st.subheader("🧠 Generated Answer Output")
    st.markdown(
        f'<div class="answer-box">{latest_chat["answer"]}</div>',
        unsafe_allow_html=True
    )
    
# ------ COMPLETE SESSION LOG HISTORY DISPLAY -------------------------
if len(st.session_state.chat_history) > 1:
    st.divider()
    st.subheader("💬 Chat Session Logs")

    for idx, history_block in enumerate(reversed(st.session_state.chat_history[:-1]), start=1):
        display_index = len(st.session_state.chat_history) - idx
        with st.expander(f"Previous Conversation Exchange #{display_index}"):
            st.markdown(f"**Query Submitted:** {history_block['question']}")
            st.markdown(f"**Response Generated:** {history_block['answer']}")

# ------ PAGE FOOTER DISPLAY -------------------------------------------
st.divider()
st.markdown("<center>Built using LangChain • ChromaDB • HuggingFace Embeddings • Groq LLaMA 3</center>", unsafe_allow_html=True)
