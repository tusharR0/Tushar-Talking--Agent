import json
import os
from pathlib import Path

from google.oauth2 import service_account
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/calendar"]

def _load_credentials():
    """Load service account credentials from a host secret or local credentials file."""
    credentials_json = os.getenv("GOOGLE_SERVICE_ACCOUNT_JSON")
    if credentials_json:
        info = json.loads(credentials_json)
        return service_account.Credentials.from_service_account_info(info, scopes=SCOPES)

    credentials_path = Path(os.getenv("GOOGLE_APPLICATION_CREDENTIALS", "credentials.json"))
    if credentials_path.is_file():
        return service_account.Credentials.from_service_account_file(
            str(credentials_path), scopes=SCOPES
        )

    raise RuntimeError(
        "Google Calendar credentials are missing. Configure GOOGLE_SERVICE_ACCOUNT_JSON "
        "in the hosting environment or add credentials.json for local development."
    )

credentials = _load_credentials()
service = build("calendar", "v3", credentials=credentials, cache_discovery=False)
calendar_id = os.getenv("GOOGLE_CALENDAR_ID", "primary")

def get_free_slots():
    return ["Tomorrow 3PM", "Friday 4PM"]

def book_event(start_time, end_time, summary):
    event = {
        "summary": summary,
        "start": {"dateTime": start_time, "timeZone": "Asia/Kolkata"},
        "end": {"dateTime": end_time, "timeZone": "Asia/Kolkata"},
    }
    return service.events().insert(calendarId=calendar_id, body=event).execute()
