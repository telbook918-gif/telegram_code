# ایمپورت pyrogram: Client برای self-bot، filters برای فیلترها.
from pyrogram import Client, filters
# email_checker: check_new_emails (تابع سفارشی برای چک Gmail API).
from email_checker import check_new_emails
# asyncio: sleep برای تاخیر async، loop.create_task برای task جدید.
import asyncio

# Client: self-bot می‌سازه (بدون bot_token). api_id/hash واقعی از my.telegram.org بذار.
# هشدار: self-bot خلاف قوانین تلگرام، حساب ممکنه بن بشه!
app = Client("email_bot", api_id=1234567, api_hash="abcdef1234567890abcdef1234567890")

# check_emails_periodically: حلقه async برای چک دوره‌ای ایمیل‌ها (while True).
async def check_emails_periodically(client, user_id):
    last_emails = set()  # set: آیدی ایمیل‌های قبلی (برای تشخیص جدید).
    while True:
        try:
            emails = check_new_emails()  # ایمیل‌های unread رو می‌گیره.
            new_emails = [email for email in emails if email["id"] not in last_emails]  # list comp: فیلتر جدیدها.
            for email in new_emails:
                # client.send_message: ایمیل جدید رو به user_id ارسال می‌کنه.
                await client.send_message(user_id, f"ایمیل جدید: {email['snippet']}")
                last_emails.add(email["id"])  # add: آیدی رو به set اضافه می‌کنه.
            await asyncio.sleep(300)  # sleep: 5 دقیقه تاخیر (غیربلاک).
        except Exception as e:
            await client.send_message(user_id, f"خطا: {str(e)}")
            await asyncio.sleep(60)  # sleep: 1 دقیقه بعد از خطا.

# @app.on_message: هندلر. filters.command("start"): فقط /start.
@app.on_message(filters.command("start"))
async def start(client, message):
    user_id = message.from_user.id  # from_user.id: آیدی فرستنده.
    await message.reply("ربات شروع به چک کردن ایمیل‌ها کرد!")
    # client.loop.create_task: task async جدید برای چک دوره‌ای (non-blocking).
    client.loop.create_task(check_emails_periodically(client, user_id))

app.run()  # self-bot رو استارت می‌زنه (polling).