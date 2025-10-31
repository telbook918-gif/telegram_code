# ایمپورت google_auth_oauthlib: InstalledAppFlow برای OAuth flow محلی (از credentials.json).
from google_auth_oauthlib.flow import InstalledAppFlow
# ایمپورت googleapiclient.discovery: build برای ساخت سرویس API (مثل Gmail v1).
from googleapiclient.discovery import build
# pickle: load/dump برای ذخیره/بارگذاری creds به عنوان فایل باینری.
import pickle
# os: path.exists برای چک وجود فایل token.pickle.
import os

# get_gmail_service: سرویس Gmail رو برمی‌گردونه (با OAuth، ذخیره در token.pickle).
def get_gmail_service():
    creds = None
    token_file = "token.pickle"  # فایل ذخیره creds.
    if os.path.exists(token_file):  # os.path.exists: چک وجود فایل (True/False).
        with open(token_file, "rb") as token:
            creds = pickle.load(token)  # pickle.load: creds رو از فایل بارگذاری می‌کنه.
    if not creds or not creds.valid:  # چک اعتبار creds.
        # InstalledAppFlow.from_client_secrets_file: flow OAuth از credentials.json (scopes: فقط خواندن ایمیل).
        flow = InstalledAppFlow.from_client_secrets_file("credentials.json", ["https://www.googleapis.com/auth/gmail.readonly"])
        # flow.run_local_server: مرورگر محلی رو باز می‌کنه برای احراز هویت (port=0: پورت تصادفی).
        creds = flow.run_local_server(port=0)
        with open(token_file, "wb") as token:
            pickle.dump(creds, token)  # pickle.dump: creds رو به فایل ذخیره می‌کنه.
    # build: سرویس Gmail API v1 رو با creds می‌سازه (credentials: OAuth token).
    return build("gmail", "v1", credentials=creds)

# check_new_emails: 5 ایمیل unread رو برمی‌گردونه (لیست dict: id/snippet).
def check_new_emails():
    service = get_gmail_service()  # سرویس رو می‌گیره.
    # service.users().messages().list: لیست پیام‌ها (userId="me": حساب فعلی، q="is:unread": unread، maxResults=5).
    results = service.users().messages().list(userId="me", q="is:unread", maxResults=5).execute()
    messages = results.get("messages", [])  # results.get: لیست idها (یا [] اگر نباشه).
    emails = []
    for message in messages:
        # service.users().messages().get: جزئیات پیام با id (userId="me").
        msg = service.users().messages().get(userId="me", id=message["id"]).execute()
        # msg["id"]/msg["snippet"]: آیدی و خلاصه ایمیل.
        emails.append({"id": msg["id"], "snippet": msg["snippet"]})
    return emails