# ایمپورت pyrogram: Client برای self-bot، filters برای فیلترها.
from pyrogram import Client, filters
# os: برای چک فایل‌ها.
import os

# Client: self-bot می‌سازه. api_id و api_hash واقعی از my.telegram.org بذار.
app = Client("my_self_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890")

# @app.on_message: هندلر. filters.command("check_session") & filters.private: فقط /check_session در DM.
@app.on_message(filters.command("check_session") & filters.private)
async def check_session(client, message):
    session_file = "my_self_bot.session"  # نام فایل سشن پیش‌فرض pyrogram.
    if os.path.exists(session_file):  # os.path.exists: چک وجود فایل (True/False برمی‌گردونه).
        await message.reply("فایل Session پیدا شد. حسابت آمادست!")
    else:
        await message.reply("فایل Session نیست. دوباره لاگین کن.")

app.run()  # self-bot رو استارت می‌زنه (polling).