
import os
import smtplib
import ssl

from email.message import EmailMessage

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field


router = APIRouter(
    prefix="/api/donation-enquiry",
    tags=["Donation Enquiry"]
)


class DonationEnquiry(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    contact: str = Field(min_length=5, max_length=150)
    amount: float | None = Field(default=None, gt=0)
    purpose: str = Field(min_length=2, max_length=100)


@router.post("")
def submit_donation_enquiry(payload: DonationEnquiry):

    smtp_username = os.getenv("SMTP_USERNAME")
    smtp_password = os.getenv("SMTP_PASSWORD")
    recipient = os.getenv("CONTACT_TO_EMAIL", "28ags09@gmail.com")
    sender = os.getenv("SMTP_FROM_EMAIL", smtp_username)

    if not smtp_username or not smtp_password or not sender:
        raise HTTPException(
            status_code=503,
            detail="Email service is not configured."
        )

    email = EmailMessage()
    email["Subject"] = "New AGS Donation Enquiry"
    email["From"] = sender
    email["To"] = recipient

    email.set_content(
        f"""
New Donation Enquiry

Name: {payload.name}
Email / Phone: {payload.contact}
Donation Amount: {payload.amount if payload.amount else "Not specified"}
Purpose: {payload.purpose}

Please contact this person regarding their enquiry.
"""
    )

    try:
        context = ssl.create_default_context()

        with smtplib.SMTP(
            os.getenv("SMTP_HOST", "smtp.gmail.com"),
            int(os.getenv("SMTP_PORT", "587")),
            timeout=20
        ) as server:
            server.starttls(context=context)
            server.login(smtp_username, smtp_password)
            server.send_message(email)

        return {
            "success": True,
            "message": "Your donation enquiry has been sent successfully."
        }

    except Exception as error:
        print(f"Donation email failed: {error}")
        raise HTTPException(
            status_code=500,
            detail="Could not send your enquiry. Please try again."
        )
