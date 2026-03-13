"""Environment-based configuration.

Values are loaded from `.env` (via python-dotenv) and/or the OS environment.

Important:
- Do not commit real credentials to source control.
- `SMTP_PORT` must be an integer in the environment.
"""

import os

from dotenv import load_dotenv

load_dotenv()

# SMTP sender credentials (used by `app/services/email_service.py`).
EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

# SMTP connection settings.
SMTP_SERVER = os.getenv("SMTP_SERVER")
SMTP_PORT = int(os.getenv("SMTP_PORT", "0"))

# MySQL connection settings (used by `app/database.py`).
MYSQL_HOST = os.getenv("MYSQL_HOST")
MYSQL_PORT = os.getenv("MYSQL_PORT")
MYSQL_DB = os.getenv("MYSQL_DB")
MYSQL_USER = os.getenv("MYSQL_USER")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")
