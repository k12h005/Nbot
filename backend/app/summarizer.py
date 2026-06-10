from typing import List, Dict
from app.llm import LLMInterface
from app.pdf_utils import chunk_text
import asyncio

class PDFSummarizer:
    def __init__(self, llm: LLMInterface):
        self.llm = llm

    async def summarize_chunks(self, chunks: List[str]) -> List[str]:
        """Summarizes individual chunks in parallel."""
        tasks = []
        for chunk in chunks:
            prompt = f"Summarize the following text briefly:\n\n{chunk}"
            tasks.append(self.llm.generate_text(prompt, system_prompt="You are an expert summarizer."))
        
        return await asyncio.gather(*tasks)

    async def get_summary(self, text: str) -> Dict[str, any]:
        """Implements map-reduce summarization."""
        chunks = chunk_text(text)
        
        if len(chunks) == 1:
            raw_summary = await self.llm.generate_text(
                f"Summarize this document and provide key bullet points. Document content:\n\n{chunks[0]}",
                system_prompt="Provide a concise summary followed by key bullet points."
            )
        else:
            # Map: Summarize chunks
            chunk_summaries = await self.summarize_chunks(chunks)
            combined_summary_text = "\n".join(chunk_summaries)
            
            # Reduce: Final summary
            raw_summary = await self.llm.generate_text(
                f"Provide a final concise summary and key bullet points based on these partial summaries:\n\n{combined_summary_text}",
                system_prompt="Consolidate focus points into a final summary and key points."
            )

        # Basic parsing (split by "Key Bullet Points" or similar if needed, 
        # but for now we'll return the raw string or structure it)
        return {
            "full_response": raw_summary,
            "short_summary": raw_summary.split("\n\n")[0] if "\n\n" in raw_summary else raw_summary,
        }

    async def answer_question(self, text: str, question: str) -> str:
        """Answers a question based on PDF context."""
        # Simple RAG: Pass text as context. For very large PDFs, we might need vector search,
        # but for this requirement, we'll use a chunk-based retrieval or simple context window.
        # To keep it simple and within the prompt limits, we'll use the first few chunks or 
        # a refined search. For now, let's use the full text if it's small, or chunks.
        
        # Limit context to avoid token overflow
        context = text[:12000] 
        prompt = f"Using the context below, answer the user's question.\n\nContext: {context}\n\nQuestion: {question}"
        return await self.llm.generate_text(prompt, system_prompt="Answer based strictly on the context provided.")
