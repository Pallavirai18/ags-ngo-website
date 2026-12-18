import base64
import hashlib
import hmac
import json
import os
import secrets
import time
from fastapi import Header, HTTPException, status

def _b64(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")

def _secret() -> bytes:
    value = os.getenv("SECRET_KEY", "")
    if len(value) < 32:
        raise RuntimeError("Set SECRET_KEY to a random value of at least 32 characters in backend/.env")
    return value.encode("utf-8")

def create_admin_token(username: str) -> str:
    payload = {"sub": username, "exp": int(time.time()) + 60 * 60 * 8}
    body = _b64(json.dumps(payload, separators=(",", ":")).encode("utf-8"))
    signature = hmac.new(_secret(), body.encode("ascii"), hashlib.sha256).digest()
    return body + "." + _b64(signature)

def verify_admin_token(authorization: str | None = Header(default=None)) -> str:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Please log in.")
    token = authorization[7:].strip()
    try:
        body, signature = token.split(".", 1)
        expected = _b64(hmac.new(_secret(), body.encode("ascii"), hashlib.sha256).digest())
        if not secrets.compare_digest(signature, expected):
            raise ValueError("Invalid signature")
        padded = body + "=" * (-len(body) % 4)
        payload = json.loads(base64.urlsafe_b64decode(padded.encode("ascii")))
        if int(payload["exp"]) < int(time.time()):
            raise ValueError("Expired")
        return str(payload["sub"])
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Session expired or invalid. Please log in.")
