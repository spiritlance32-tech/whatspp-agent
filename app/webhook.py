from fastapi import APIRouter, Request
from app.router import route_message

router = APIRouter()

@router.post("/webhook")
async def whatsapp_webhook(request: Request):
    payload = await request.json()
    return await route_message(payload)

@router.get("/webhook")
def verify_webhook(
    hub_mode: str = None,
    hub_challenge: str = None,
    hub_verify_token: str = None
):
    import os
    if hub_verify_token == os.getenv("META_VERIFY_TOKEN"):
        return int(hub_challenge)
    return {"error": "Invalid token"}
