import hmac
import os
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session
from ..admin_auth import create_admin_token, verify_admin_token
from ..database import get_db
from ..models import ContactMessage

router = APIRouter(prefix="/api/admin", tags=["Admin"])

class AdminLogin(BaseModel):
    username: str = Field(min_length=1, max_length=80)
    password: str = Field(min_length=1, max_length=200)

@router.post("/login")
def admin_login(payload: AdminLogin):
    username = os.getenv("ADMIN_USERNAME", "")
    password = os.getenv("ADMIN_PASSWORD", "")
    if not username or not password:
        raise HTTPException(status_code=503, detail="Admin credentials are not configured. Set them in backend/.env.")
    valid_user = hmac.compare_digest(payload.username, username)
    valid_password = hmac.compare_digest(payload.password, password)
    if not (valid_user and valid_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect username or password.")
    return {"access_token": create_admin_token(username), "token_type": "bearer", "expires_in": 28800}

@router.get("/messages")
def list_contact_messages(
    _admin: str = Depends(verify_admin_token),
    db: Session = Depends(get_db),
):
    messages = db.scalars(select(ContactMessage).order_by(ContactMessage.created_at.desc())).all()
    return [
        {
            "id": item.id,
            "name": item.name,
            "phone": item.phone,
            "email": item.email,
            "subject": item.subject,
            "message": item.message,
            "created_at": item.created_at.isoformat() if item.created_at else None,
        }
        for item in messages
    ]
