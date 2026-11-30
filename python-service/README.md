# PinCatch Python Service

**Purpose:** Pinterest Pin URL validation and official API media inspection for Pins accessible to an authorized account.

A dedicated FastAPI service for campaign performance metrics and time-series summaries.

## Requirements

- Python 3.11+

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

## API

- `GET /health`
- `GET /api/v1/capabilities`
- `POST /api/v1/tools/execute` with `{"tool":"campaign_performance","input":{...}}`
- `POST /api/v1/analytics/{action}` with `{"data":{...}}`
- OpenAPI docs: `/docs`

Run tests:

```bash
pytest -q
```

This service is called by the NestJS API for the product's business calculator. Keep it on a private network; do not expose it publicly without authentication, rate limiting, and request logging.

Set `PINTEREST_ACCESS_TOKEN` to a server-side token with the `pins:read` scope. This endpoint only accesses Pins available to the authenticated token account or shared boards. It does not scrape private content or bypass Pinterest access controls.
