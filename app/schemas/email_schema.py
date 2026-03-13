from pydantic import BaseModel, EmailStr


class EmailRequest(BaseModel):
    """Request schema for `POST /send-email`.

    - `recipient` uses `EmailStr` to enforce email-format validation.
    """
    recipient: EmailStr
    subject: str
    message: str
    