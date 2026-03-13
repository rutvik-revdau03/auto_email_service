from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.database import Base


class EmailLog(Base):
    """Represents one email send attempt.

    A row is inserted for each call to `send_email()`, with `status` indicating
    whether SMTP succeeded.
    """
    __tablename__ = "email_logs"

    id = Column(Integer, primary_key=True, index=True)
    recipient = Column(String(255))
    subject = Column(String(255))
    status = Column(String(50))
    created_at = Column(DateTime, default=datetime.utcnow)
    