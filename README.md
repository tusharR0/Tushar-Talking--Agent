# Tushar Talking Agent

A conversational scheduling assistant built with **Python, FastAPI, Streamlit, and Google Calendar API**. It parses natural-language scheduling requests, checks calendar availability, proposes a slot, and creates an event after confirmation.

## Architecture
- **Streamlit (`app.py`)** — chat interface.
- **FastAPI (`main.py`)** — HTTP API (`POST /`) and health endpoint (`GET /health`).
- **Agent (`agent.py`)** — date/time parsing, availability checks, and confirmation workflow.
- **Google Calendar (`calendar_utils.py`)** — reads events and inserts bookings.

## Deploy the backend to Render
1. Push this repository to GitHub.
2. In Render, choose **New → Blueprint** and select this repository. Render reads `render.yaml`.
3. In the Render service environment, add `GOOGLE_CREDENTIALS_JSON` as the complete JSON contents of your Google service-account key. Do not commit this JSON file to GitHub.
4. Set `GOOGLE_CALENDAR_ID` to the calendar ID you want to use. The default is `primary`.
5. Deploy. Confirm the health endpoint returns JSON at `https://YOUR-SERVICE.onrender.com/health`.

### Google Calendar setup
1. Enable the Google Calendar API in your Google Cloud project.
2. Create a service account and download its JSON key.
3. Share the target Google Calendar with the service account's email address and grant permission to **Make changes to events**.
4. Set `GOOGLE_CALENDAR_ID` to that calendar's ID (often the calendar owner's email address, not necessarily `primary`).

The service account's own `primary` calendar is not automatically the same as your personal Google Calendar. Share the calendar explicitly and use its calendar ID.

## Deploy the frontend to Streamlit Community Cloud
1. Create a new app from this GitHub repository.
2. Set the main file path to `app.py`.
3. In **App settings → Secrets**, add:

```toml
BACKEND_URL = "https://YOUR-SERVICE.onrender.com"
```

4. Reboot the Streamlit app and test a calendar availability request.

## Local development
Install dependencies:
```bash
pip install -r requirements.txt
```

Set `GOOGLE_APPLICATION_CREDENTIALS` to the path of your local service-account JSON file (keep it out of Git), then run the API:
```bash
uvicorn main:app --reload
```

In a second terminal, run the frontend:
```bash
streamlit run app.py
```

By default, the frontend uses `http://127.0.0.1:8000` locally. To override it, set `BACKEND_URL` or configure Streamlit secrets.

## Environment variables
| Variable | Where | Purpose |
|---|---|---|
| `GOOGLE_CREDENTIALS_JSON` | Render | Full service-account JSON as a secret |
| `GOOGLE_CALENDAR_ID` | Render | Calendar to read/write |
| `FRONTEND_ORIGIN` | Render | Allowed Streamlit origin for CORS |
| `BACKEND_URL` | Streamlit Secrets | Deployed FastAPI base URL |
| `GOOGLE_APPLICATION_CREDENTIALS` | Local only | Path to local JSON key file |

**Security:** Never commit Google service-account keys, `.env` files, or Streamlit secrets. If a credential was ever committed, revoke and rotate it in Google Cloud.

## Health check
`GET /health` returns `{"status":"ok","service":"tushar-talking-agent"}` when the API is running and its startup configuration is valid.