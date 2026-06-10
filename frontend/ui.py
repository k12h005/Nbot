import streamlit as st

def set_page_config():
    st.set_page_config(
        page_title="PDF Chat Summarizer",
        page_icon="📄",
        layout="wide"
    )

def apply_custom_css():
    st.markdown("""
        <style>
        .main {
            background-color: #f8f9fa;
        }
        .stButton>button {
            border-radius: 8px;
            height: 3em;
            width: 100%;
            background-color: #4a90e2;
            color: white;
            font-weight: bold;
        }
        .stChatInputContainer {
            padding-bottom: 20px;
        }
        .summary-card {
            padding: 20px;
            background-color: white;
            border-radius: 12px;
            border: 1px solid #e0e0e0;
            box-shadow: 2px 2px 10px rgba(0,0,0,0.05);
            margin-bottom: 20px;
        }
        .key-points {
            font-size: 0.9em;
            color: #444;
        }
        </style>
    """, unsafe_allow_html=True)

def display_summary(summary_data):
    if not summary_data:
        return
    
    st.markdown("### 📄 Document Summary")
    with st.container():
        st.markdown(f"""
            <div class="summary-card">
                {summary_data.get('full_response')}
            </div>
        """, unsafe_allow_html=True)

def sidebar_status(message, type="info"):
    if type == "info":
        st.sidebar.info(message)
    elif type == "success":
        st.sidebar.success(message)
    elif type == "error":
        st.sidebar.error(message)
