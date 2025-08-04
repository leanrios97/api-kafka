from fastapi import FastAPI
from src.api.routes.message import router as message_router

app = FastAPI(title="Kafka FastAPI Demo")

app.include_router(message_router, prefix="/messages", tags=["messages"])