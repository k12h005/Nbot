# 🤖 PDF Chat Summarizer Bot

A production-ready full-stack application built with FastAPI, Streamlit, and Docker. This bot allows users to upload PDFs, generate automated summaries using a map-reduce strategy, and chat with the document content via a RAG-style interface powered by Grok LLM.

## 🚀 Features
- **PDF Upload**: Supports files up to 20MB.
- **Text Extraction**: Uses PyMuPDF for high-quality text extraction.
- **Map-Reduce Summarization**: Efficiently handles large PDFs by chunking and merging summaries.
- **Interactive Chat**: Ask questions about your PDF and get context-aware answers.
- **Modern UI**: Clean, ChatGPT-style chat interface built with Streamlit.
- **Dockerized**: Easy deployment using Docker and Docker Compose.

## 🛠 Tech Stack
- **Backend**: FastAPI (Python)
- **Frontend**: Streamlit
- **PDF Processing**: PyMuPDF (fitz)
- **LLM**: Grok-2 API (via OpenAI compatible wrapper)
- **Containerization**: Docker & Docker Compose

## 📦 Project Structure
```
project/
├── backend/
│   ├── app/
│   │   ├── main.py         # Entry point
│   │   ├── routes.py       # API Endpoints
│   │   ├── pdf_utils.py    # Extraction & Chunking
│   │   ├── llm.py          # LLM Interface
│   │   └── summarizer.py   # Summarization Logic
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── app.py              # Main Streamlit App
│   ├── ui.py               # UI Components & Custom CSS
│   ├── requirements.txt
│   └── Dockerfile
├── docker-compose.yml
└── README.md
```

## 🏁 Quick Start

### 1. Prerequisites
- Docker and Docker Compose installed.
- Grok API Key (configured in `.env`).

### 2. Run the application
Navigate to the root directory and run:
```bash
docker-compose up --build
```

### 3. Access the interfaces
- **Frontend**: [http://localhost:8501](http://localhost:8501)
- **Backend API**: [http://localhost:8000](http://localhost:8000)
- **API Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)

## ⚙️ Configuration
The application uses environment variables for configuration. Edit the `.env` file to set your `GROK_API_KEY`.

## 🛡 Engineering Highlights
- **Async/Await**: Implementation of asynchronous endpoints and parallel chunk processing.
- **Modular Design**: Clear separation between PDF processing, LLM logic, and API routes.
- **Robust Error Handling**: Logging and validation for file types, sizes, and API failures.
- **Clean Code**: Follows Pydantic and Type Hinting best practices.
