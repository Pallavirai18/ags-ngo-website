
import os
import smtplib
import ssl

from email.message import EmailMessage

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import ContactMessage
from ..schemas import ContactMessageCreate, ContactMessageResponse


router = APIRouter(prefix="/api/contact", tags=["Contact"])


def send_contact_email(message):
    smtp_host = os.getenv("SMTP_HOST", "smtp.gmail.com")
    smtp_port = int(os.getenv("SMTP_PORT", "587"))
    smtp_username = os.getenv("SMTP_USERNAME")
    smtp_password = os.getenv("SMTP_PASSWORD")
    recipient = os.getenv("CONTACT_TO_EMAIL", "28ags09@gmail.com")
    sender = os.getenv("SMTP_FROM_EMAIL", smtp_username)

    if not smtp_username or not smtp_password or not sender:
        return False

    email = EmailMessage()
    email["Subject"] = f"New NGO Website Enquiry: {message.subject}"
    email["From"] = sender
    email["To"] = recipient
    email["Reply-To"] = message.email

    email.set_content(
        f"""
New contact form submission

Name: {message.name}
Phone: {message.phone or "Not provided"}
Email: {message.email}
Subject: {message.subject}

Message:
{message.message}
"""
    )

    try:
        context = ssl.create_default_context()

        with smtplib.SMTP(smtp_host, smtp_port, timeout=20) as server:
            server.starttls(context=context)
            server.login(smtp_username, smtp_password)
            server.send_message(email)

        return True

    except Exception as error:
        print(f"Email sending failed: {error}")
        return False


@router.post(
    "",
    response_model=ContactMessageResponse,
    status_code=status.HTTP_201_CREATED
)
def create_contact_message(
    payload: ContactMessageCreate,
    db: Session = Depends(get_db)
):
    message = ContactMessage(**payload.model_dump())

    try:
        db.add(message)
        db.commit()
        db.refresh(message)

        email_sent = send_contact_email(message)

        return ContactMessageResponse(
            id=message.id,
            name=message.name,
            email=message.email,
            subject=message.subject,
            message=message.message,
            email_sent=email_sent
        )

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not save your message. Please try again."
        )
