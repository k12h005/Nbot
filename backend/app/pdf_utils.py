import fitz  # PyMuPDF
from typing import List
import re

def extract_text_from_pdf(file_path: str) -> str:
    """Extracts text from a PDF file and cleans it."""
    text = ""
    try:
        with fitz.open(file_path) as doc:
            for page in doc:
                text += page.get_text()
        
        # Clean formatting
        text = re.sub(r'\s+', ' ', text).strip()
        return text
    except Exception as e:
        raise Exception(f"Failed to extract text from PDF: {str(e)}")

def chunk_text(text: str, chunk_size: int = 4000, overlap: int = 500) -> List[str]:
    """Splits text into chunks for LLM processing."""
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += (chunk_size - overlap)
    return chunks
