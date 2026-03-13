"""Email sending service.

Contains the core workflow:
- build an email message (MIME)
- send it via SMTP (TLS)
- log the outcome to the database
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from app.config import EMAIL_ADDRESS, EMAIL_PASSWORD, SMTP_SERVER, SMTP_PORT
from app.database import SessionLocal
from app.models.email_log import EmailLog


def send_email(recipient, subject, message):
    """Send an email and persist a send log.

    Args:
        recipient: target email address
        subject: email subject line
        message: plain-text email content

    Returns:
        A small JSON-serializable dict: {"status": "sent" | "failed"}
    """
    db = SessionLocal()

    msg = MIMEMultipart()

    msg["From"] = EMAIL_ADDRESS
    msg["To"] = recipient
    msg["Subject"] = subject

    msg.attach(MIMEText(message, "plain"))

    try:

        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

        server.send_message(msg)

        server.quit()

        status = "sent"

    except Exception as e:

        # For production, prefer structured logging (and avoid printing secrets).
        print("Email error:", e)
        status = "failed"

    log = EmailLog(
        recipient=recipient,
        subject=subject,
        status=status
    )

    db.add(log)
    db.commit()
    db.close()

    return {"status": status}
