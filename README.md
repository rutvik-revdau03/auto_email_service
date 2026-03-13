# Automatic Email Service (FastAPI + SMTP + MySQL)

This project exposes a small **FastAPI** API to send emails via **SMTP** and store a send log in **MySQL** using **SQLAlchemy**.

## What it does

- Provides an HTTP endpoint `POST /send-email`
- Sends an email using configured SMTP credentials
- Writes a record to MySQL (`email_logs` table) with `recipient`, `subject`, `status`, and `created_at`

## Tech stack

- **API**: FastAPI + Uvicorn
- **Email**: Python `smtplib` (TLS)
- **Database**: MySQL + SQLAlchemy
- **Config**: `python-dotenv` (`.env`)

## Project structure

- `app/main.py`: FastAPI app creation + router registration + DB table creation
- `app/config.py`: environment variable loading
- `app/database.py`: SQLAlchemy engine + session factory
- `app/routers/email_router.py`: HTTP API route(s)
- `app/services/email_service.py`: SMTP send + DB logging
- `app/schemas/email_schema.py`: request validation schema (Pydantic)
- `app/models/email_log.py`: SQLAlchemy model for email logs

## Setup

### 1) Create and activate a virtual environment

Windows PowerShell:

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2) Install dependencies

```bash
pip install -r requirements.txt
```

### 3) Configure environment variables

Create a `.env` file in the project root (next to `requirements.txt`).

You can start from `.env.example`:

```bash
copy .env.example .env
```

Then fill values:

- `EMAIL_ADDRESS`: SMTP login email (sender)
- `EMAIL_PASSWORD`: SMTP password / app password
- `SMTP_SERVER`: SMTP host (example: `smtp.gmail.com`)
- `SMTP_PORT`: SMTP port (example: `587`)
- `MYSQL_HOST`, `MYSQL_PORT`, `MYSQL_DB`, `MYSQL_USER`, `MYSQL_PASSWORD`: MySQL connection settings

**Security note**: do not commit `.env`. It typically contains passwords.

### 4) Ensure MySQL database exists

Create the database referenced by `MYSQL_DB`, for example:

```sql
CREATE DATABASE email_service;
```

On startup, the app creates the `email_logs` table automatically (via SQLAlchemy `metadata.create_all`).

## Run the API

From the project root:

```bash
uvicorn app.main:app --reload
```

FastAPI docs will be available at:

- Swagger UI: `http://127.0.0.1:8000/docs`
- OpenAPI JSON: `http://127.0.0.1:8000/openapi.json`

## API usage

### Send an email

Endpoint:

- `POST /send-email`

Body:

```json
{
  "recipient": "user@example.com",
  "subject": "Hello",
  "message": "This is a test email."
}
```

Example (PowerShell):

```bash
curl -X POST "http://127.0.0.1:8000/send-email" ^
  -H "Content-Type: application/json" ^
  -d "{\"recipient\":\"user@example.com\",\"subject\":\"Hello\",\"message\":\"This is a test\"}"
```

Response:

```json
{ "status": "sent" }
```

Possible statuses:

- `sent`
- `failed`

## Workflow (high level)

1. Client calls `POST /send-email` with recipient/subject/message
2. `app/routers/email_router.py` validates input via `EmailRequest`
3. `app/services/email_service.py`:
   - builds an email message
   - connects to SMTP, starts TLS, logs in, sends the message
   - logs the result to MySQL (`email_logs`)
4. API returns `{ "status": "sent" | "failed" }`

## Troubleshooting

- **Gmail SMTP**: you may need a Google *App Password* (and 2FA enabled). Regular account passwords often fail.
- **DB connection errors**: confirm MySQL is running and credentials/host/port/db name are correct.
- **SMTP_PORT type errors**: `SMTP_PORT` must be a number in `.env` (example `587`).

## Notes / limitations

- Sending email is currently synchronous (the HTTP request waits for SMTP). For higher volume, you’d typically queue jobs (Celery/RQ) or use FastAPI background tasks.
- Failures are logged with `status="failed"`. The current API does not return the error message (only prints it server-side).

