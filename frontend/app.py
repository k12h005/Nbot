import streamlit as st
import requests
import os
from ui import set_page_config, apply_custom_css, display_summary, sidebar_status

# Constants
BACKEND_URL = os.getenv("BACKEND_URL", "http://backend:8000")

set_page_config()
apply_custom_css()

# Initialize session state
if "doc_id" not in st.session_state:
    st.session_state.doc_id = None
if "summary" not in st.session_state:
    st.session_state.summary = None
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
st.sidebar.title("Configuration ⚙️")
pdf_file = st.sidebar.file_uploader("Upload PDF", type=["pdf"])

if pdf_file and st.session_state.doc_id is None:
    with st.sidebar:
        with st.spinner("Processing PDF..."):
            files = {"file": (pdf_file.name, pdf_file.getvalue(), "application/pdf")}
            try:
                response = requests.post(f"{BACKEND_URL}/upload", files=files)
                if response.status_code == 200:
                    st.session_state.doc_id = response.json()["document_id"]
                    sidebar_status("Successfully uploaded PDF!", "success")
                else:
                    sidebar_status(f"Upload failed: {response.text}", "error")
            except Exception as e:
                sidebar_status(f"Connection error: {str(e)}", "error")

if st.sidebar.button("Generate Summary") and st.session_state.doc_id:
    with st.spinner("Summarizing..."):
        try:
            response = requests.post(f"{BACKEND_URL}/summarize", json={"document_id": st.session_state.doc_id})
            if response.status_code == 200:
                st.session_state.summary = response.json()
            else:
                st.error("Summarization failed.")
        except Exception as e:
            st.error(f"Summarization error: {str(e)}")

if st.sidebar.button("Clear Session"):
    for key in st.session_state.keys():
        del st.session_state[key]
    st.rerun()

# Layout
st.title("🤖 PDF Chat Summarizer")

col1, col2 = st.columns([1, 1.5])

with col1:
    if st.session_state.summary:
        display_summary(st.session_state.summary)
    else:
        st.info("Upload a PDF and click 'Generate Summary' to start.")

with col2:
    st.markdown("### 💬 Chat with your PDF")
    
    # Display chat history
    chat_container = st.container(height=500)
    for message in st.session_state.messages:
        with chat_container.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    if prompt := st.chat_input("Ask something about the PDF..."):
        if not st.session_state.doc_id:
            st.warning("Please upload a PDF first.")
        else:
            # Display user message
            st.session_state.messages.append({"role": "user", "content": prompt})
            with chat_container.chat_message("user"):
                st.markdown(prompt)

            # Get response from backend
            with chat_container.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    try:
                        response = requests.post(
                            f"{BACKEND_URL}/chat", 
                            json={"document_id": st.session_state.doc_id, "question": prompt}
                        )
                        if response.status_code == 200:
                            answer = response.json()["answer"]
                            st.markdown(answer)
                            st.session_state.messages.append({"role": "assistant", "content": answer})
                        else:
                            st.error("Failed to get answer from backend.")
                    except Exception as e:
                        st.error(f"Chat error: {str(e)}")
