import json
import os
import pickle
import base64
from email.mime.text import MIMEText

from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request

SCOPES = [
    'https://www.googleapis.com/auth/gmail.readonly',
    'https://www.googleapis.com/auth/gmail.send'
]

BASE_DIR   = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKEN_PATH = os.path.join(BASE_DIR, "token.pickle")
CREDS_PATH = os.path.join(BASE_DIR, "credentials.json")


def authenticate_gmail():
    creds = None
    if not os.path.exists(CREDS_PATH):
        raise FileNotFoundError(
            f"credentials.json not found at {CREDS_PATH}. "
            "Download it from Google Cloud Console and place it next to manage.py."
        )
    if os.path.exists(TOKEN_PATH):
        try:
            with open(TOKEN_PATH, "rb") as f:
                creds = pickle.load(f)
        except Exception:
            creds = None
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            try:
                creds.refresh(Request())
            except Exception:
                creds = None
        if not creds:
            flow  = InstalledAppFlow.from_client_secrets_file(CREDS_PATH, SCOPES)
            creds = flow.run_local_server(port=8081)
        with open(TOKEN_PATH, "wb") as f:
            pickle.dump(creds, f)
    return build("gmail", "v1", credentials=creds)


def fetch_emails_safe(label="INBOX", max_results=10):
    try:
        service  = authenticate_gmail()
        results  = service.users().messages().list(
            userId="me", maxResults=max_results, labelIds=[label]
        ).execute()
        messages = results.get("messages", [])
        out = []
        for msg in messages:
            data    = service.users().messages().get(userId="me", id=msg["id"]).execute()
            headers = data["payload"]["headers"]
            sender  = next((h["value"] for h in headers if h["name"] == "From"), "Unknown")
            subject = next((h["value"] for h in headers if h["name"] == "Subject"), "No Subject")
            snippet = data.get("snippet", "")
            out.append({"sender": sender, "subject": subject, "snippet": snippet})
        return out, None
    except FileNotFoundError as e:
        return [], str(e)
    except Exception as e:
        return [], str(e)


# ── Page views ───────────────────────────────────────────────────────────────

def home(request):
    return render(request, "home.html")

def menu(request):
    return render(request, "menu.html")

def voice_login(request):
    return JsonResponse({"status": "success"})

def inbox(request):
    emails, err = fetch_emails_safe("INBOX")
    return render(request, "inbox.html", {"emails": emails, "error": err})

def read_emails(request):
    emails, _   = fetch_emails_safe("INBOX")
    return JsonResponse({"emails": emails})

def trash_emails(request):
    emails, err = fetch_emails_safe("TRASH")
    return render(request, "trash.html", {"emails": emails, "error": err})

def sent_emails(request):
    try:
        service  = authenticate_gmail()
        results  = service.users().messages().list(
            userId="me", maxResults=10, labelIds=["SENT"]
        ).execute()
        messages = results.get("messages", [])
        out = []
        for msg in messages:
            data    = service.users().messages().get(userId="me", id=msg["id"]).execute()
            headers = data["payload"]["headers"]
            to      = next((h["value"] for h in headers if h["name"].lower() == "to"), "Unknown")
            subject = next((h["value"] for h in headers if h["name"].lower() == "subject"), "No Subject")
            snippet = data.get("snippet", "")
            out.append({"to": to, "subject": subject, "snippet": snippet})
        err = None
    except Exception as e:
        out, err = [], str(e)
    return render(request, "sent.html", {"emails": out, "error": err})


@csrf_exempt
def compose(request):
    if request.method == "GET":
        return render(request, "compose.html")
    data = json.loads(request.body.decode("utf-8"))
    recipient = data.get("recipient", "")
    subject   = data.get("subject", "")
    body      = data.get("body", "")
    if not all([recipient, subject, body]):
        return JsonResponse({"status": "error", "message": "All fields required."}, status=400)
    try:
        service = authenticate_gmail()
        mime    = MIMEText(body)
        mime["to"]      = recipient
        mime["subject"] = subject
        mime["from"]    = "me"
        raw = {"raw": base64.urlsafe_b64encode(mime.as_bytes()).decode("utf-8")}
        service.users().messages().send(userId="me", body=raw).execute()
        return JsonResponse({"status": "success", "message": "Email sent!"})
    except Exception as e:
        return JsonResponse({"status": "error", "message": str(e)}, status=500)
