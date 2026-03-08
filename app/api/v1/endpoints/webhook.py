from fastapi import APIRouter, Request
from pydantic import BaseModel
from app.services.ai_service import get_ai_service, LLMProvider
from app.services.storage_service import VectorStorageService
from app.core.security import get_current_user_id

router = APIRouter()

VERIFY_TOKEN = "my_verify_token"


@router.get("/whatsapp")
def verify_webhook(hub_mode: str = None, hub_verify_token: str = None, hub_challenge: str = None):
    if hub_mode == "subscribe" and hub_verify_token == VERIFY_TOKEN:
        print(hub_challenge)
        return int(hub_challenge)
    return "Verification failed"


@router.post("/whatsapp")
async def whatsapp_webhook(request: Request):

    data = await request.json()
    import ipdb; ipdb.set_trace()
    message = data["entry"][0]["changes"][0]["value"]["messages"][0]["text"]["body"]
    user = data["entry"][0]["changes"][0]["value"]["messages"][0]["from"]

    # # call LLM
    # ai_reply = call_llm(message)

    # send_whatsapp_message(user, ai_reply)

    return {"status": "ok"}