import json
import os

from google.oauth2 import service_account
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/calendar"]


def _load_credentials():
    # Production: store the full service-account JSON in Render as
    # GOOGLE_CREDENTIALS_JSON. Local development can use GOOGLE_APPLICATION_CREDENTIALS
    # pointing to a credentials file that is NOT committed to Git.
    credentials_json = os.getenv("GOOGLE_CREDENTIALS_JSON")
    if credentials_json:
        info = json.loads(credentials_json)
        return service_account.Credentials.from_service_account_info(info, scopes=SCOPES)

    credentials_path = os.getenv("GOOGLE_APPLICATION_CREDENTIALS", "credentials.json")
    if os.path.isfile(credentials_path):
        return service_account.Credentials.from_service_account_file(
            credentials_path, scopes=SCOPES
        )

    raise RuntimeError(
        "Google Calendar credentials are not configured. Set GOOGLE_CREDENTIALS_JSON "
        "in the hosting service environment."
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
