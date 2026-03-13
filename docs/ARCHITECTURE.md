# Architecture / Workflow

## Overview

This service provides a single responsibility:

- accept an HTTP request to send an email
- send that email via SMTP
- persist a log row in MySQL indicating whether the email was sent or failed

The API is built with **FastAPI**, and the database layer uses **SQLAlchemy**.

## Data flow (request → email → log)

1. **HTTP request**
   - Client calls `POST /send-email` with JSON body:
     - `recipient` (validated email)
     - `subject`
     - `message`

2. **Validation**
   - `app/schemas/email_schema.py` defines `EmailRequest`.
   - FastAPI parses JSON into `EmailRequest` and rejects invalid requests automatically (e.g., invalid email format).

3. **Routing**
   - `app/routers/email_router.py` defines the endpoint handler.
   - The handler calls `app/services/email_service.py:send_email(...)`.

4. **Email sending**
   - `send_email()`:
     - builds a MIME message with `From`, `To`, `Subject`
     - starts an SMTP connection (`SMTP_SERVER`, `SMTP_PORT`)
     - upgrades connection to TLS (`starttls()`)
     - logs in using `EMAIL_ADDRESS` and `EMAIL_PASSWORD`
     - sends the message
   - If SMTP fails, the function marks the send as `failed`.

5. **Persistence**
   - A SQLAlchemy session is created from `SessionLocal` (`app/database.py`).
   - A row is inserted into `email_logs` using the SQLAlchemy model `EmailLog` (`app/models/email_log.py`).
   - `status` is stored as `"sent"` or `"failed"`.

6. **Response**
   - The API returns a small JSON response:
     - `{ "status": "sent" }` or `{ "status": "failed" }`

## Modules and responsibilities

- `app/main.py`
  - App object creation (`FastAPI(...)`)
  - Router registration (`include_router(...)`)
  - DB table creation on import/startup (`Base.metadata.create_all`)

- `app/config.py`
  - Loads configuration from environment (`python-dotenv`)

- `app/database.py`
  - Creates SQLAlchemy engine and session factory

- `app/models/email_log.py`
  - Defines `EmailLog` table mapping

- `app/schemas/email_schema.py`
  - Defines request schema used by the endpoint

- `app/services/email_service.py`
  - Contains the SMTP logic and DB logging

- `app/routers/email_router.py`
  - Exposes the `/send-email` endpoint

## Database schema

Table: `email_logs`

- `id` (int, primary key)
- `recipient` (varchar)
- `subject` (varchar)
- `status` (varchar)
- `created_at` (datetime, default = current UTC time)

## Configuration

Configuration is loaded from `.env` (or OS environment variables).

See `.env.example` for the full list.

