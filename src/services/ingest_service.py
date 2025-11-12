from typing import List
from fastapi import UploadFile
from schemas.ingest import UploadParams
from adapters.groq_client import GroqClient
from adapters.pinecone_client import PineconeClient
import PyPDF2

class IngestionService:
    def __init__(self):
        self.groq = GroqClient()
        self.pinecone = PineconeClient(index_name="demo_index")

    async def extract_text(self, file: UploadFile) -> str:
        if file.filename.endswith(".txt"):
            return (await file.read()).decode("utf-8")
        elif file.filename.endswith(".pdf"):
            reader = PyPDF2.PdfReader(await file.read())
            text = ""
            for page in reader.pages:
                text += page.extract_text() or ""
            return text
        else:
            raise ValueError("Unsupported file type")

    def chunk_text(self, text: str, params: UploadParams) -> List[str]:
        chunks = []
        if params.chunk_strategy == "sliding":
            start = 0
            while start < len(text):
                end = start + params.chunk_size
                chunk = text[start:end]
                chunks.append(chunk)
                start += params.chunk_size - params.overlap
        elif params.chunk_strategy == "section":
            # simple split by paragraph
            for para in text.split("\n\n"):
                if para.strip():
                    chunks.append(para.strip())
        return chunks

    async def process_file(self, file: UploadFile, params: UploadParams) -> str:
        text = await self.extract_text(file)
        chunks = self.chunk_text(text, params)
        embeddings = await self.groq.embed_texts(chunks)

        # Prepare vectors for Pinecone
        vectors = [{"id": str(i), "values": emb, "metadata": {"text": chunk}} 
                   for i, (chunk, emb) in enumerate(zip(chunks, embeddings))]

        await self.pinecone.upsert(vectors)
        return f"Processed {len(chunks)} chunks from {file.filename}"
    

    
