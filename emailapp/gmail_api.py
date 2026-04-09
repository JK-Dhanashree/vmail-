
import os
import pickle
import base64
from django.http import JsonResponse
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']
SCOPES = [
    'https://www.googleapis.com/auth/gmail.readonly',
    'https://www.googleapis.com/auth/gmail.send'
]


import os
import pickle
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from django.shortcuts import render

# SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

def authenticate_gmail():
    """Authenticate Gmail API and return a service object."""
    creds = None
    if os.path.exists("token.pickle"):
        with open("token.pickle", "rb") as token:
            creds = pickle.load(token)
    
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
            creds = flow.run_local_server(port=0)
        with open("token.pickle", "wb") as token:
            pickle.dump(creds, token)
    
    return build("gmail", "v1", credentials=creds)



def fetch_recent_emails():
    """Fetches the 5 most recent emails from Gmail."""
    service = authenticate_gmail()
    results = service.users().messages().list(userId="me", maxResults=5, labelIds=["INBOX"]).execute()
    messages = results.get("messages", [])
    
    email_list = []
    for msg in messages:
        msg_data = service.users().messages().get(userId="me", id=msg["id"]).execute()
        headers = msg_data["payload"]["headers"]
        sender, subject, snippet = "", "", msg_data.get("snippet", "")

        for header in headers:
            if header["name"] == "From":
                sender = header["value"]
            if header["name"] == "Subject":
                subject = header["value"]
        
        email_list.append({
            "sender": sender,
            "subject": subject,
            "snippet": snippet,
        })
    
    return email_list

def read_emails(request):
    service = authenticate_gmail()
    results = service.users().messages().list(userId='me', maxResults=5).execute()
    messages = results.get('messages', [])

    email_list = []
    for msg in messages:
        msg_data = service.users().messages().get(userId='me', id=msg['id']).execute()
        headers = msg_data["payload"]["headers"]
        
        sender, subject, snippet = "Unknown", "No Subject", msg_data.get("snippet", "")

        for header in headers:
            if header["name"] == "From":
                sender = header["value"]
            if header["name"] == "Subject":
                subject = header["value"]
        
        email_list.append({
            "sender": sender,
            "subject": subject,
            "snippet": snippet,
        })

    return JsonResponse({"emails": email_list})  # ✅ Return properly formatted JSON

from django.http import JsonResponse
from email.mime.text import MIMEText
import base64

import json
from django.http import JsonResponse
from email.mime.text import MIMEText
import base64

# def send_email(request):
#     if request.method == 'POST':
#         try:
#             # Parse the JSON data from the request body
#             data = json.loads(request.body)
#             recipient = data.get('recipient')
#             subject = data.get('subject')
#             body = data.get('body')

#             # Check if all fields are provided
#             if not recipient or not subject or not body:
#                 return JsonResponse({'status': 'error', 'message': 'All fields are required.'})

#             service = authenticate_gmail()
#             message = MIMEText(body)
#             message['to'] = recipient
#             message['subject'] = subject
#             raw = base64.urlsafe_b64encode(message.as_bytes()).decode()

#             # Send the email
#             service.users().messages().send(userId='me', body={'raw': raw}).execute()
#             return JsonResponse({'status': 'success', 'message': 'Email sent successfully!'})

#         except Exception as e:
#             # Log the error for debugging
#             print(f"Error sending email: {e}")  # This will show in your server console
#             return JsonResponse({'status': 'error', 'message': str(e)})

#     # Render the compose.html template for GET requests
#     return render(request, 'compose.html')

# def read_emails(request):
#     service = authenticate_gmail()
#     results = service.users().messages().list(userId='me', maxResults=5).execute()
#     messages = results.get('messages', [])

#     print("Fetched messages:", messages)  # ✅ Debugging line

#     email_list = []
#     for msg in messages:
#         msg_data = service.users().messages().get(userId='me', id=msg['id']).execute()
#         snippet = msg_data.get('snippet', '')
#         email_list.append(snippet)

#     print("Email snippets:", email_list)  # ✅ Debugging line

#     return JsonResponse({'emails': email_list})
