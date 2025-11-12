from fastapi import FastAPI
from src.api import ingest, chat, bookings

app = FastAPI(title="RAG Backend API")

app.include_router(ingest.router, prefix="/api/v1/ingest", tags=["Ingestion"])
app.include_router(chat.router, prefix="/api/v1/chat", tags=["Chat"])
app.include_router(bookings.router, prefix="/api/v1/bookings", tags=["Booking"])
