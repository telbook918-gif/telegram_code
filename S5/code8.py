# ایمپورت pyrogram: Client برای self-bot، filters برای فیلترها.
from pyrogram import Client, filters
# sqlite3: برای دیتابیس SQLite. datetime: برای فرمت تاریخ.
import sqlite3
from datetime import datetime

# Client: self-bot می‌سازه (بدون bot_token). api_id و api_hash واقعی از my.telegram.org بذار.
# هشدار: self-bot خلاف قوانین تلگرام، حساب ممکنه بن بشه!
app = Client("my_account", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890")

# init_db: جدول messages رو می‌سازه (IF NOT EXISTS).
def init_db():
    # sqlite3.connect: اتصال به دیتابیس (important.db می‌سازه اگر نباشه).
    conn = sqlite3.connect("important.db")
    cursor = conn.cursor()
    # cursor.execute: CREATE TABLE با ستون‌ها (message_id کلید اصلی).
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            message_id INTEGER PRIMARY KEY,
            chat_id INTEGER,
            text TEXT,
            sender_id INTEGER,
            date TEXT
        )
    """)
    conn.commit()  # تغییرات رو ذخیره می‌کنه.
    conn.close()  # اتصال رو می‌بنده.

# save_message: پیام رو در DB ذخیره می‌کنه (INSERT).
def save_message(message_id, chat_id, text, sender_id, date):
    conn = sqlite3.connect("important.db")
    cursor = conn.cursor()
    # cursor.execute: INSERT با پارامترها (? امن ضد SQL injection).
    cursor.execute(
        "INSERT INTO messages (message_id, chat_id, text, sender_id, date) VALUES (?, ?, ?, ?, ?)",
        (message_id, chat_id, text, sender_id, date)
    )
    conn.commit()
    conn.close()

# get_messages: همه پیام‌ها رو از DB برمی‌گردونه (SELECT).
def get_messages():
    conn = sqlite3.connect("important.db")
    cursor = conn.cursor()
    cursor.execute("SELECT message_id, chat_id, text, sender_id, date FROM messages")
    # cursor.fetchall: همه ردیف‌ها رو به عنوان tuple لیست برمی‌گردونه.
    messages = cursor.fetchall()
    conn.close()
    return messages

init_db()  # جدول رو اولیه‌سازی می‌کنه.

# @app.on_message: هندلر. filters.command("important") & filters.private: فقط /important در DM.
@app.on_message(filters.command("important") & filters.private)
async def list_important(client, message):
  # دیباگ trigger.
    messages = get_messages()
    response = "پیام‌های مهم:\n"
    for msg in messages:
        # msg[1]/etc: ایندکس tuple (chat_id/sender_id/text/date).
        response += f"چت: {msg[1]}، فرستنده: {msg[3]}، متن: {msg[2]}، تاریخ: {msg[4]}\n"
    await message.reply(response or "هیچ پیام مهمی نیست!")  # reply: لیست یا خالی.

# @app.on_message: هندلر. filters.text & (private | group) & ~filters.command(["important"]): متن در DM/گروه، بدون /important (~ not).
@app.on_message(filters.text & (filters.private | filters.group) & ~filters.command(["important"]))
async def save_important(client, message):
    print(f"text handler trigger شد: {message.text[:20]}...")  # دیباگ متن.
    if "مهم" in message.text.lower():  # چک case-insensitive.
        # message.date.strftime: تاریخ رو فرمت می‌کنه (YYYY-MM-DD HH:MM:SS).
        date = message.date.strftime("%Y-%m-%d %H:%M:%S")
        # message.id/chat.id/from_user.id: آیدی پیام/چت/فرستنده.
        save_message(message.id, message.chat.id, message.text, message.from_user.id, date)
        await message.reply("پیام مهم ذخیره شد تو دیتابیس!")
        print("ذخیره شد!")  # دیباگ ذخیره.

app.run()  # self-bot رو استارت می‌زنه (polling).