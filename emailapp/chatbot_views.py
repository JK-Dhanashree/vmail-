import json
import os
import base64
import urllib.request
import urllib.error
from email.mime.text import MIMEText

from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from .views import authenticate_gmail, fetch_emails_safe


def get_api_key():
    """Get OpenRouter key - checks env var and settings file."""
    # 1. Environment variable (preferred)
    key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if key:
        return key

    # 2. Fallback: read from a local key file next to manage.py
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    key_file = os.path.join(base, "openrouter_key.txt")
    if os.path.exists(key_file):
        with open(key_file) as f:
            key = f.read().strip()
        if key:
            return key

    return ""


def call_ai(messages, system="You are a helpful email assistant."):
    """Call OpenRouter free LLaMA-3 model."""
    api_key = get_api_key()

    if not api_key:
        return (
            "NOKEY",
            "The OpenRouter API key is not set. "
            "Please create a file called openrouter_key.txt next to manage.py "
            "and paste your key inside it, then restart the server."
        )

    payload = json.dumps({
        # "model": "meta-llama/llama-3-8b-instruct:free",
      "model": "openrouter/free",
    #    "model": "mistralai/mistral-7b-instruct:free",
       
        # "messages": [{"role": "system", "content": system}] + messages,
        "messages": [{"role": "user", "content": system}, {"role": "assistant", "content": "Understood."}] + messages,
        "max_tokens": 800,
    }).encode("utf-8")

    req = urllib.request.Request(
        "https://openrouter.ai/api/v1/chat/completions",
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "HTTP-Referer":  "http://localhost:8000",
            "X-Title":       "VMail Voice Assistant",
        },
        method="POST"
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            result = json.loads(resp.read().decode("utf-8"))
            text = result["choices"][0]["message"]["content"].strip()
            return "OK", text
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="ignore")
        if e.code == 401:
            return "ERR", (
                "Your OpenRouter API key is invalid or expired. "
                "Please go to openrouter.ai, create a new key, "
                "and save it in the openrouter_key.txt file next to manage.py."
            )
        return "ERR", f"AI service error {e.code}: {body[:200]}"
    except Exception as e:
        return "ERR", f"Could not reach AI service: {str(e)}"


def chatbot_page(request):
    return render(request, "chatbot.html")


@csrf_exempt
def chatbot_api(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST required"}, status=405)

    data   = json.loads(request.body.decode("utf-8"))
    action = data.get("action")

    # ── Summarise emails ──────────────────────────────────
    if action == "summarise":
        emails, err = fetch_emails_safe("INBOX", max_results=10)
        if err:
            msg = f"I could not access your Gmail inbox. Please make sure you have completed the Google sign-in."
            return JsonResponse({"reply": msg, "speak": msg})
        if not emails:
            msg = "Your inbox appears to be empty."
            return JsonResponse({"reply": msg, "speak": msg})

        email_text = "\n\n".join([
            f"From: {e['sender']}\nSubject: {e['subject']}\nPreview: {e['snippet']}"
            for e in emails
        ])
        system = (
            "You are a voice email assistant for a visually impaired user. "
            "Summarise ONLY the important emails. Skip newsletters and promotions. "
            "For each important email: who it is from, what it is about, and why it matters. "
            "Use simple spoken language. Number each email. Keep each to 2 sentences. "
            "End by saying how many important emails there are total."
        )
        status, reply = call_ai(
            [{"role": "user", "content": f"My recent emails:\n\n{email_text}\n\nSummarise the important ones."}],
            system=system
        )
        if status != "OK":
            return JsonResponse({"reply": reply, "speak": reply, "error": True})
        speak = reply.replace("**", "").replace("*", "").replace("#", "")
        return JsonResponse({"reply": reply, "speak": speak})

    # ── Generate draft ──────────────────────────────────
    elif action == "compose_generate":
        tone      = data.get("tone", "formal")
        subject   = data.get("subject", "")
        recipient = data.get("recipient", "")
        context   = data.get("context", "")

        system = (
            "You are an expert email writer for a visually impaired user. "
            "Write a complete ready-to-send email body only. "
            "Do NOT include a subject line in the body. "
            f"Tone: {tone}. Start with a greeting. End appropriately."
        )
        prompt = (
            f"Write a {tone} email.\n"
            f"Subject: {subject}\n"
            f"Recipient: {recipient or 'the recipient'}\n"
            f"Details: {context or 'none'}\nWrite only the email body."
        )
        status, draft = call_ai([{"role": "user", "content": prompt}], system=system)
        if status != "OK":
            return JsonResponse({"reply": draft, "speak": draft, "error": True})
        speak = (
            f"I have drafted your email. Here it is. {draft}. "
            "Say send to send this email, refine to make changes, or cancel to start over."
        )
        return JsonResponse({"reply": draft, "draft": draft, "speak": speak})

    # ── Refine draft ──────────────────────────────────
    elif action == "compose_refine":
        original = data.get("original", "")
        feedback = data.get("feedback", "")
        tone     = data.get("tone", "formal")

        system = (
            "You are an expert email editor for a visually impaired user. "
            "Rewrite the email based on feedback. Return only the improved email body."
        )
        prompt = (
            f"Original email:\n{original}\n\n"
            f"Feedback: {feedback}\n\nRewrite with improvements. Keep tone: {tone}."
        )
        status, draft = call_ai([{"role": "user", "content": prompt}], system=system)
        if status != "OK":
            return JsonResponse({"reply": draft, "speak": draft, "error": True})
        speak = (
            f"I have refined your email. Here is the updated version. {draft}. "
            "Say send to send, or refine again to make more changes."
        )
        return JsonResponse({"reply": draft, "draft": draft, "speak": speak})

    # ── Send email ──────────────────────────────────
    elif action == "compose_send":
        recipient = data.get("recipient", "")
        subject   = data.get("subject", "")
        body      = data.get("body", "")

        if not all([recipient, subject, body]):
            msg = "I could not send the email. The recipient, subject, or body is missing."
            return JsonResponse({"reply": msg, "speak": msg, "sent": False})
        try:
            service = authenticate_gmail()
            mime    = MIMEText(body)
            mime["to"]      = recipient
            mime["subject"] = subject
            mime["from"]    = "me"
            raw = {"raw": base64.urlsafe_b64encode(mime.as_bytes()).decode("utf-8")}
            service.users().messages().send(userId="me", body=raw).execute()
            msg = f"Your email has been sent successfully to {recipient}."
            return JsonResponse({"reply": msg, "speak": msg, "sent": True})
        except Exception as e:
            msg = f"Sorry, I could not send the email. {str(e)}"
            return JsonResponse({"reply": msg, "speak": msg, "sent": False})

    return JsonResponse({"error": "Unknown action"}, status=400)
