import hmac
import hashlib
from fastapi import APIRouter, Header, HTTPException

router = APIRouter(prefix="/webhook", tags=["webhook"])


def verify_signature(secret: str, body: bytes, signature: str) -> bool:
    mac = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(mac, signature)


@router.post("/receive")
async def receive_webhook(x_signature: str = Header(None), body: bytes | None = None):
    # In production, lookup secret by source and verify
    secret = "webhook_secret"
    if not x_signature or body is None:
        raise HTTPException(status_code=400, detail="Missing signature or body")
    if not verify_signature(secret, body, x_signature):
        raise HTTPException(status_code=401, detail="Invalid signature")
    return {"ok": True}


