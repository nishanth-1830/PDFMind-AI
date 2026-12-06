import os
import httpx
from dotenv import load_dotenv

load_dotenv()

URL = os.getenv("SUPABASE_URL", "").rstrip("/")
KEY = os.getenv("SUPABASE_KEY", "")
HEADERS = {
    "apikey": KEY,
    "Authorization": f"Bearer {KEY}",
    "Content-Type": "application/json",
}


def insert(table, row):
    """Save one row in Supabase. Never breaks the app if it fails."""
    if not URL or not KEY:
        return
    try:
        httpx.post(f"{URL}/rest/v1/{table}", json=row, headers=HEADERS, timeout=10)
    except Exception:
        pass


def delete_document(session_id, doc_id):
    if not URL or not KEY:
        return
    try:
        httpx.delete(
            f"{URL}/rest/v1/documents",
            params={"session_id": f"eq.{session_id}", "doc_id": f"eq.{doc_id}"},
            headers=HEADERS, timeout=10,
        )
    except Exception:
        pass