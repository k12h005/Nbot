from fastapi import APIRouter, UploadFile, File, HTTPException, Body
from app.pdf_utils import extract_text_from_pdf
from app.llm import get_llm
from app.summarizer import PDFSummarizer
import os
import shutil
import uuid
from loguru import logger

router = APIRouter()
llm = get_llm()
summarizer = PDFSummarizer(llm)

# Temporary storage for extracted text (In-memory for this simple demo)
# In production, use Redis or a DB
doc_storage = {}

@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")
    
    # Check file size (10-20MB limit)
    # We'll check via temporary file or similar if needed, but for now:
    temp_path = f"temp_{uuid.uuid4()}.pdf"
    try:
        with open(temp_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        file_size = os.path.getsize(temp_path)
        if file_size > 20 * 1024 * 1024:
            os.remove(temp_path)
            raise HTTPException(status_code=400, detail="File too large (Max 20MB)")

        extracted_text = extract_text_from_pdf(temp_path)
        os.remove(temp_path)

        if not extracted_text:
            raise HTTPException(status_code=400, detail="Could not extract text from PDF")

        doc_id = str(uuid.uuid4())
        doc_storage[doc_id] = extracted_text
        
        logger.info(f"Uploaded and processed PDF: {file.filename} (ID: {doc_id})")
        return {"document_id": doc_id, "message": "PDF processed successfully"}
    
    except Exception as e:
        logger.error(f"Error processing PDF: {str(e)}")
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/summarize")
async def summarize_doc(document_id: str = Body(..., embed=True)):
    if document_id not in doc_storage:
        raise HTTPException(status_code=404, detail="Document not found")
    
    text = doc_storage[document_id]
    try:
        result = await summarizer.get_summary(text)
        return result
    except Exception as e:
        logger.error(f"Summarization error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Summarization failed: {str(e)}")

@router.post("/chat")
async def chat_with_doc(document_id: str = Body(...), question: str = Body(...)):
    if document_id not in doc_storage:
        raise HTTPException(status_code=404, detail="Document not found")
    
    text = doc_storage[document_id]
    try:
        answer = await summarizer.answer_question(text, question)
        return {"answer": answer}
    except Exception as e:
        logger.error(f"Chat error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Chat failed: {str(e)}")
