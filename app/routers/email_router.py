"""HTTP routes for email-related operations."""

from fastapi import APIRouter

from app.schemas.email_schema import EmailRequest
from app.services.email_service import send_email

router = APIRouter()


@router.post("/send-email")
def send_email_api(data: EmailRequest):
    """API endpoint to send an email.

    FastAPI validates the request body using `EmailRequest` before this function runs.
    """
    return send_email(
        data.recipient,
        data.subject,
        data.message
    )
