from fastapi import APIRouter
from app.api.v1.endpoints import upload, chat, webhook

api_router = APIRouter()
api_router.include_router(upload.router, prefix="/documents", tags=["Upload"])
api_router.include_router(chat.router, prefix="/chat", tags=["AI Query"])
api_router.include_router(webhook.router, prefix="/webhook", tags=["Webhook Response"])