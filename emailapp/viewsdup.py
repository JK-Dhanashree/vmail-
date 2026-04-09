import os
import speech_recognition as sr
from gtts import gTTS
import pygame
import time
from django.shortcuts import render
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials



# Initialize recognizer
recognizer = sr.Recognizer()

import speech_recognition as sr
import os
import pygame
from gtts import gTTS

def speak(text):
    media_dir = "media"
    os.makedirs(media_dir, exist_ok=True)  # Ensure media folder exists

    output_path = os.path.join(media_dir, "output.mp3")  # Save in a writable location
    tts = gTTS(text=text, lang="en")
    
    try:
        tts.save(output_path)  # Save the speech output
        pygame.mixer.init()
        pygame.mixer.music.load(output_path)
        pygame.mixer.music.play()
    except Exception as e:
        print(f"Error in playing audio: {e}")

import speech_recognition as sr

import speech_recognition as sr

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🔊 Speak now...")  
        recognizer.adjust_for_ambient_noise(source, duration=1)  # Reduce noise  
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)  # Listen longer  

    try:
        email = recognizer.recognize_google(audio)  # Convert to text  
        print(f"✅ Recognized: {email}")  # Print captured text  
        return email
    except sr.UnknownValueError:
        print("❌ Could not understand audio. Try speaking louder and clearly.")
        return "Unknown"
    except sr.RequestError:
        print("⚠️ Could not request results, check internet connection.")
        return "Error"



# def voice_login(request):
#     """Handle voice-based login."""
#     speak("Welcome to VMail. Please say your email address.")
#     email = listen()
#     if not email:
#         return render(request, 'emailapp/login.html', {'error': "Couldn't recognize email."})
    
#     speak(f"You said {email}. Confirm? Yes or No")
#     confirmation = listen()
#     if confirmation != "yes":
#         speak("Please try again.")
#         return voice_login(request)
    
#     if email == "dhanashreejk@gmail.com":  # Only allow your email for now
#         speak(f"You are logged in as {email}. What would you like to do? Compose, Inbox, Sent, or Trash?")
#         action = listen()
#         return render(request, 'emailapp/dashboard.html', {'email': email, 'action': action})
#     else:
#         speak("Access denied.")
#         return render(request, 'emailapp/login.html', {'error': "Invalid email."})

from django.http import JsonResponse  # ✅ Fix import error
import speech_recognition as sr

def recognize_speech():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Adjusting for background noise...")
        recognizer.adjust_for_ambient_noise(source, duration=2)  # Increase duration
        print("🎤 Say something...")
        try:
            audio = recognizer.listen(source, timeout=15, phrase_time_limit=8)  # Increase timeout
            text = recognizer.recognize_google(audio)
            return text
        except sr.UnknownValueError:
            return "❌ Could not understand audio. Try again."
        except sr.RequestError:
            return "⚠️ Could not reach Google API."


from django.http import JsonResponse

def voice_login(request):
    return JsonResponse({"status": "success", "message": "Voice login works!"})




import os
import pickle
import base64
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from django.shortcuts import render

SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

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

# def inbox(request):
#     emails = fetch_recent_emails()  # Fix function call
#     context = {'emails': emails[:5]}  # Slice the first 5 emails
#     return render(request, 'inbox.html', context)


from django.shortcuts import render

# from django.shortcuts import render

# def inbox_view(request):
#     emails = []  # Fetch emails here
#     return render(request, "inbox.html", {"emails": emails})

from django.shortcuts import render
from .gmail_api import read_emails  # ✅ Import read_emails function

# def inbox_view(request):
#     """Fetch and display the 5 most recent emails in the inbox."""
#     response = read_emails(request)  # Call API
#     emails = response.content.decode()  # Convert JSON response to text
#     return render(request, "emailapp/inbox.html", {"emails": emails})


from django.shortcuts import render
from .views import fetch_recent_emails

def inbox_view(request):
    emails = fetch_recent_emails()
    return render(request, "inbox.html", {"emails": emails})

from django.shortcuts import render
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials

# def inbox(request):
#     creds = Credentials.from_authorized_user_file('token.json')  # Ensure 'token.json' exists
#     service = build('gmail', 'v1', credentials=creds)

#     results = service.users().messages().list(userId='me', maxResults=10).execute()
#     messages = results.get('messages', [])

#     emails = []
#     for msg in messages:
#         msg_data = service.users().messages().get(userId='me', id=msg['id']).execute()
#         emails.append({
#             'snippet': msg_data['snippet'],  # Short preview of email
#             'id': msg_data['id']
#         })

#     return render(request, 'inbox.html', {'emails': emails})

from django.shortcuts import render
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials

# def inbox(request):
#     creds = Credentials.from_authorized_user_file('token.json')  # Ensure 'token.json' exists
#     service = build('gmail', 'v1', credentials=creds)

#     results = service.users().messages().list(userId='me', maxResults=10).execute()
#     messages = results.get('messages', [])

#     emails = []
#     for msg in messages:
#         msg_data = service.users().messages().get(userId='me', id=msg['id']).execute()
#         emails.append({
#             'snippet': msg_data['snippet'],  # Short preview of email
#             'id': msg_data['id']
#         })

#     return render(request, 'inbox.html', {'emails': emails})


# emailapp/views.py

from django.shortcuts import render
from .views import fetch_recent_emails  # Import the function

def inbox(request):
    emails = fetch_recent_emails()  # Fetch emails using the function
    return render(request, "inbox.html", {"emails": emails})


# emailapp/views.py
print("Inbox view called...")