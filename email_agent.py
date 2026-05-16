import os, sys
from anthropic import Anthropic
from dotenv import load_dotenv
load_dotenv()
MODEL = "claude-sonnet-4-20250514"

def claude(prompt, system="", max_tokens=2000, tools=None, messages=None):
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        sys.exit("Set ANTHROPIC_API_KEY (copy .env.example to .env).")
    c = Anthropic(api_key=key)
    kw = dict(model=MODEL, max_tokens=max_tokens,
              messages=messages or [{"role": "user", "content": prompt}])
    if system: kw["system"] = system
    if tools: kw["tools"] = tools
    r = c.messages.create(**kw)
    if tools: return r
    return "".join(b.text for b in r.content if b.type == "text")



import base64, os
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/gmail.modify"]

def _svc():
    creds = Credentials.from_authorized_user_file(
        os.environ.get("GMAIL_TOKEN_JSON", "token.json"), SCOPES)
    return build("gmail", "v1", credentials=creds)

def process(max_n=5):
    svc = _svc()
    msgs = svc.users().messages().list(userId="me", maxResults=max_n,
                                       q="is:unread").execute().get("messages", [])
    for m in msgs:
        full = svc.users().messages().get(userId="me", id=m["id"],
                                          format="full").execute()
        snippet = full.get("snippet", "")
        verdict = claude(f"Is this email important? Reply IMPORTANT or NORMAL, "
                         f"then a one-line draft reply.\n\n{snippet}")
        print(f"\n--- {m['id']} ---\n{snippet[:120]}\n=> {verdict}")
        if verdict.upper().startswith("IMPORTANT"):
            svc.users().messages().modify(
                userId="me", id=m["id"],
                body={"addLabelIds": ["STARRED"]}).execute()

if __name__ == "__main__":
    process()
