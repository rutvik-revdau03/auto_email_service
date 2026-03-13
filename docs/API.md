# API Documentation

## Base URL

When running locally via Uvicorn:

- `http://127.0.0.1:8000`

## Interactive docs

FastAPI automatically exposes:

- Swagger UI: `/docs`
- OpenAPI JSON: `/openapi.json`

## Endpoint: Send Email

### `POST /send-email`

Sends an email via SMTP and logs the result in MySQL.

#### Request body

Content-Type: `application/json`

```json
{
  "recipient": "user@example.com",
  "subject": "Hello",
  "message": "This is a test email."
}
```

Validation rules:

- `recipient` must be a valid email address (Pydantic `EmailStr`)
- `subject` and `message` are required strings

#### Response

On success:

```json
{ "status": "sent" }
```

On failure (SMTP error, config error, etc.):

```json
{ "status": "failed" }
```

#### Example requests

PowerShell:

```bash
curl -X POST "http://127.0.0.1:8000/send-email" ^
  -H "Content-Type: application/json" ^
  -d "{\"recipient\":\"user@example.com\",\"subject\":\"Hello\",\"message\":\"This is a test\"}"
```

